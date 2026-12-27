-- Run after supabase_schema.sql. Do not grant access to other learners' progress.
begin;
alter table public.user_profiles add column if not exists username text;
create unique index if not exists tora_username on public.user_profiles(lower(username)) where username is not null and username <> '';

create table if not exists public.tora_wallet (
  uid uuid primary key references auth.users(id) on delete cascade,
  balance integer not null default 0 check(balance >= 0),
  credited date
);
alter table public.tora_wallet enable row level security;
revoke all on public.tora_wallet from public,anon,authenticated;

-- Credit each eligible calendar month once, including months away.
create or replace function public.tora_hearts(spend boolean default false)
returns integer language plpgsql security definer set search_path='' as $$
declare
  u uuid := auth.uid();
  sub public.subscriptions%rowtype;
  w public.tora_wallet%rowtype;
  first_month date;
  last_month date;
  credits integer;
begin
  if u is null then raise exception 'Sign in required'; end if;
  insert into public.tora_wallet(uid) values(u) on conflict do nothing;
  select * into w from public.tora_wallet where uid=u for update;
  select * into sub from public.subscriptions where user_id=u;
  if sub.status='active' then
    first_month:=greatest(date_trunc('month',sub.updated_at at time zone 'Asia/Dhaka')::date,
                          (w.credited+interval '1 month')::date);
    last_month:=date_trunc('month',least(now(),sub.expires_at-interval '1 microsecond') at time zone 'Asia/Dhaka')::date;
    if first_month<=last_month then
      credits:=1+(extract(year from last_month)-extract(year from first_month))*12+
                   extract(month from last_month)-extract(month from first_month);
      w.balance:=w.balance+credits;
      w.credited:=last_month;
    end if;
  end if;
  if spend then
    if w.balance<1 then raise exception 'No heart available'; end if;
    w.balance:=w.balance-1;
  end if;
  update public.tora_wallet set balance=w.balance,credited=w.credited where uid=u;
  return w.balance;
end $$;
revoke all on function public.tora_hearts(boolean) from public,anon;
grant execute on function public.tora_hearts(boolean) to authenticated;

-- Progress is synced as JSON strings. Ignore malformed or legacy entries.
create or replace function public.tora_parse(raw text) returns jsonb
language plpgsql immutable set search_path='' as $$
begin
  return raw::jsonb;
exception when invalid_text_representation then return null;
end $$;

revoke all on function public.tora_parse(text) from public,anon,authenticated;

create or replace function public.tora_leaders(weekly boolean default true)
returns table(pos bigint,learner text,avatar text,streak bigint,xp bigint,mine boolean)
language sql stable security definer set search_path='' as $$
with cal as (
  select (now() at time zone 'Asia/Dhaka')::date as td,
         date_trunc('week',now() at time zone 'Asia/Dhaka')::date as mon
), source as materialized (
  select p.user_id,p.username,p.avatar_url,public.tora_parse(g.progress_data->>'jft_habit_v1') as h
  from public.user_profiles p join public.user_progress g using(user_id)
  where auth.uid() is not null and nullif(p.username,'') is not null
), scores as (
  select s.user_id,s.username,s.avatar_url,
    case when h->>'lastDate' in ((td-1)::text,td::text) and h->>'streak' ~ '^[0-9]{1,12}$'
      then least((h->>'streak')::bigint,case when weekly then case when h->>'lastDate'=td::text then td-mon+1 else td-mon end else (h->>'streak')::bigint end)
      else 0 end as days,
    case when weekly then (
      select coalesce(sum((h->'days'->(mon+i)::text->>'xp')::bigint),0)::bigint
      from generate_series(0,td-mon) i where h->'days'->(mon+i)::text->>'xp' ~ '^[0-9]{1,12}$')
      when h->>'xp' ~ '^[0-9]{1,15}$' then (h->>'xp')::bigint else 0 end as points
  from source s cross join cal
), ranked as (
  select row_number() over(order by days desc,points desc,user_id) as rn,* from scores where points>0
)
select rn,left(username,24),left(avatar_url,80000),days,points,user_id=auth.uid()
from ranked where rn<=50 or user_id=auth.uid() order by rn;
$$;
revoke all on function public.tora_leaders(boolean) from public,anon;
grant execute on function public.tora_leaders(boolean) to authenticated;

create table if not exists public.tora_quota(
  uid uuid primary key references auth.users(id) on delete cascade,
  day date not null,
  used integer not null
);
alter table public.tora_quota enable row level security;
revoke all on public.tora_quota from public,anon,authenticated;
create or replace function public.tora_ask_slot(learner uuid)
returns boolean language plpgsql security definer set search_path='' as $$
begin
  insert into public.tora_quota as q values(learner,(now() at time zone 'Asia/Dhaka')::date,1)
  on conflict(uid) do update set day=excluded.day,
    used=case when q.day=excluded.day then q.used+1 else 1 end
  where q.day<>excluded.day or q.used<20;
  return found;
end $$;
revoke all on function public.tora_ask_slot(uuid) from public,anon,authenticated;
grant execute on function public.tora_ask_slot(uuid) to service_role;
commit;
