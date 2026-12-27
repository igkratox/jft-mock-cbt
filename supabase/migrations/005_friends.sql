-- Part A: Monthly Ranking, Friends System, Online Status & Verified Premium Badge
begin;

alter table public.user_profiles add column if not exists last_seen_at timestamptz;

create table if not exists public.friendships (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  friend_id uuid not null references auth.users(id) on delete cascade,
  status text not null default 'pending' check (status in ('pending','accepted')),
  created_at timestamptz not null default now(),
  unique(user_id, friend_id),
  check (user_id <> friend_id)
);

alter table public.friendships enable row level security;

drop policy if exists "Read own friendships" on public.friendships;
create policy "Read own friendships" on public.friendships for select
  using (auth.uid() = user_id or auth.uid() = friend_id);

drop policy if exists "Send friend request" on public.friendships;
create policy "Send friend request" on public.friendships for insert
  with check (auth.uid() = user_id and status = 'pending');

drop policy if exists "Accept incoming request" on public.friendships;
create policy "Accept incoming request" on public.friendships for update
  using (auth.uid() = friend_id and status = 'pending')
  with check (auth.uid() = friend_id and status = 'accepted');

drop policy if exists "Remove or cancel friendship" on public.friendships;
create policy "Remove or cancel friendship" on public.friendships for delete
  using (auth.uid() = user_id or auth.uid() = friend_id);

create or replace function public.tora_ping() returns void
language sql security definer set search_path='' as $$
  update public.user_profiles set last_seen_at = now() where user_id = auth.uid();
$$;
revoke all on function public.tora_ping() from public,anon;
grant execute on function public.tora_ping() to authenticated;

create or replace function public.tora_leaders_v2(mode text default 'monthly')
returns table(pos bigint,learner text,avatar text,streak bigint,xp bigint,mine boolean,is_pro boolean,uid uuid)
language sql stable security definer set search_path='' as $$
with cal as (
  select (now() at time zone 'Asia/Dhaka')::date as td,
         date_trunc('month',now() at time zone 'Asia/Dhaka')::date as mstart
), my_friends as (
  select case when f.user_id = auth.uid() then f.friend_id else f.user_id end as fid
  from public.friendships f
  where f.status = 'accepted' and (f.user_id = auth.uid() or f.friend_id = auth.uid())
), source as materialized (
  select p.user_id, p.username, p.avatar_url,
    public.tora_parse(g.progress_data->>'jft_habit_v1') as h,
    exists(select 1 from public.subscriptions sub where sub.user_id = p.user_id and sub.status = 'active' and (sub.expires_at is null or sub.expires_at > now())) as pro
  from public.user_profiles p
  join public.user_progress g using(user_id)
  where auth.uid() is not null and nullif(p.username,'') is not null
    and (mode <> 'friends' or p.user_id = auth.uid() or p.user_id in (select fid from my_friends))
), scores as (
  select s.user_id, s.username, s.avatar_url, s.pro,
    case when h->>'lastDate' in ((td-1)::text, td::text) and h->>'streak' ~ '^[0-9]{1,12}$'
      then least((h->>'streak')::bigint, case when h->>'lastDate'=td::text then td-mstart+1 else td-mstart end)
      else 0 end as days,
    (
      select coalesce(sum((h->'days'->(mstart+i)::text->>'xp')::bigint),0)::bigint
      from generate_series(0, td-mstart) i
      where h->'days'->(mstart+i)::text->>'xp' ~ '^[0-9]{1,12}$'
    ) as points
  from source s cross join cal
), ranked as (
  select row_number() over(order by days desc, points desc, user_id) as rn, *
  from scores where points > 0 or mode = 'friends'
)
select rn, left(username,24), left(avatar_url,80000), days, points, user_id=auth.uid(), pro, user_id
from ranked where rn <= 50 or user_id = auth.uid() order by rn;
$$;
revoke all on function public.tora_leaders_v2(text) from public,anon;
grant execute on function public.tora_leaders_v2(text) to authenticated;

create or replace function public.tora_friends_list()
returns table(fid uuid,username text,full_name text,avatar text,is_pro boolean,online boolean,streak bigint,xp bigint,status text,is_incoming boolean)
language sql stable security definer set search_path='' as $$
with cal as (select (now() at time zone 'Asia/Dhaka')::date as td),
my_f as (
  select case when f.user_id = auth.uid() then f.friend_id else f.user_id end as uid,
         f.status,
         (f.friend_id = auth.uid()) as incoming
  from public.friendships f
  where auth.uid() is not null and (f.user_id = auth.uid() or f.friend_id = auth.uid())
)
select p.user_id, left(coalesce(p.username,''),24), left(coalesce(p.full_name,''),60), left(p.avatar_url,80000),
  exists(select 1 from public.subscriptions sub where sub.user_id = p.user_id and sub.status = 'active' and (sub.expires_at is null or sub.expires_at > now())),
  (p.last_seen_at is not null and p.last_seen_at > now() - interval '2 minutes'),
  case when h->>'lastDate' in ((td-1)::text, td::text) and h->>'streak' ~ '^[0-9]{1,12}$' then (h->>'streak')::bigint else 0 end,
  case when h->>'xp' ~ '^[0-9]{1,15}$' then (h->>'xp')::bigint else 0 end,
  m.status, m.incoming
from my_f m
join public.user_profiles p on p.user_id = m.uid
left join public.user_progress g on g.user_id = m.uid
cross join cal
cross join lateral (select public.tora_parse(g.progress_data->>'jft_habit_v1') as h) hb
order by (m.status = 'pending' and m.incoming) desc, (p.last_seen_at is not null and p.last_seen_at > now() - interval '2 minutes') desc, p.username;
$$;
revoke all on function public.tora_friends_list() from public,anon;
grant execute on function public.tora_friends_list() to authenticated;

create or replace function public.tora_user_card(target_uid uuid)
returns table(uid uuid,username text,full_name text,avatar text,is_pro boolean,online boolean,streak bigint,xp bigint,friend_status text,is_incoming boolean)
language sql stable security definer set search_path='' as $$
with cal as (select (now() at time zone 'Asia/Dhaka')::date as td),
rel as (
  select f.status, (f.friend_id = auth.uid()) as incoming
  from public.friendships f
  where (f.user_id = auth.uid() and f.friend_id = target_uid) or (f.friend_id = auth.uid() and f.user_id = target_uid)
  limit 1
)
select p.user_id, left(coalesce(p.username,''),24), left(coalesce(p.full_name,''),60), left(p.avatar_url,80000),
  exists(select 1 from public.subscriptions sub where sub.user_id = p.user_id and sub.status = 'active' and (sub.expires_at is null or sub.expires_at > now())),
  (p.last_seen_at is not null and p.last_seen_at > now() - interval '2 minutes'),
  case when h->>'lastDate' in ((td-1)::text, td::text) and h->>'streak' ~ '^[0-9]{1,12}$' then (h->>'streak')::bigint else 0 end,
  case when h->>'xp' ~ '^[0-9]{1,15}$' then (h->>'xp')::bigint else 0 end,
  coalesce((select status from rel),'none'),
  coalesce((select incoming from rel),false)
from public.user_profiles p
left join public.user_progress g on g.user_id = p.user_id
cross join cal
cross join lateral (select public.tora_parse(g.progress_data->>'jft_habit_v1') as h) hb
where auth.uid() is not null and p.user_id = target_uid;
$$;
revoke all on function public.tora_user_card(uuid) from public,anon;
grant execute on function public.tora_user_card(uuid) to authenticated;

create or replace function public.tora_find_user(q text)
returns uuid
language sql stable security definer set search_path='' as $$
  select user_id from public.user_profiles
  where auth.uid() is not null and lower(username) = lower(trim(leading '@' from trim(q)))
  limit 1;
$$;
revoke all on function public.tora_find_user(text) from public,anon;
grant execute on function public.tora_find_user(text) to authenticated;

commit;
