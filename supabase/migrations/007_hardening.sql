-- Part 1 Hardening Migration: Audit Logs, Indexes, Timestamps, Soft Deletes, Constraints, FKs, IDOR Fixes
-- Run in Supabase Dashboard -> SQL Editor (after previous schema files)
begin;

-- 1. Audit Log Table (service_role only)
create table if not exists public.audit_logs (
  id bigint generated always as identity primary key,
  actor_id uuid references auth.users(id) on delete set null,
  action text not null check (length(trim(action)) > 0),
  target_table text not null default '',
  target_id text not null default '',
  meta jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);
alter table public.audit_logs enable row level security;
revoke all on public.audit_logs from public, anon, authenticated;
create index if not exists audit_logs_created_idx on public.audit_logs(created_at desc);

-- 2. Missing Search Indexes
create index if not exists payment_requests_email_idx on public.payment_requests(lower(email));
create index if not exists payment_requests_user_status_idx on public.payment_requests(user_id, status);
create index if not exists payment_requests_phone_idx on public.payment_requests(sender_phone) where sender_phone <> '';
create index if not exists friendships_friend_status_idx on public.friendships(friend_id, status);

-- 3. Consistent created_at & updated_at + auto-touch trigger
create or replace function public.tora_touch_updated_at()
returns trigger language plpgsql as $$
begin
  new.updated_at := now();
  return new;
end $$;

alter table public.user_progress add column if not exists created_at timestamptz not null default now();
alter table public.subscriptions add column if not exists created_at timestamptz not null default now();
alter table public.user_profiles add column if not exists created_at timestamptz not null default now();
alter table public.site_config add column if not exists created_at timestamptz not null default now();
alter table public.coupons add column if not exists updated_at timestamptz not null default now();
alter table public.payment_requests add column if not exists updated_at timestamptz not null default now();
alter table public.sms_logs add column if not exists updated_at timestamptz not null default now();
alter table public.friendships add column if not exists updated_at timestamptz not null default now();
alter table public.challenge_rooms add column if not exists updated_at timestamptz not null default now();
alter table public.tora_wallet add column if not exists created_at timestamptz not null default now();
alter table public.tora_wallet add column if not exists updated_at timestamptz not null default now();
alter table public.tora_quota add column if not exists created_at timestamptz not null default now();
alter table public.tora_quota add column if not exists updated_at timestamptz not null default now();
alter table public.challenge_players add column if not exists created_at timestamptz not null default now();
alter table public.challenge_players add column if not exists updated_at timestamptz not null default now();

drop trigger if exists trg_payment_requests_touch on public.payment_requests;
create trigger trg_payment_requests_touch before update on public.payment_requests for each row execute function public.tora_touch_updated_at();
drop trigger if exists trg_coupons_touch on public.coupons;
create trigger trg_coupons_touch before update on public.coupons for each row execute function public.tora_touch_updated_at();
drop trigger if exists trg_site_config_touch on public.site_config;
create trigger trg_site_config_touch before update on public.site_config for each row execute function public.tora_touch_updated_at();

-- 4. Soft Deletes (restorable records)
alter table public.payment_requests add column if not exists deleted_at timestamptz;
alter table public.coupons add column if not exists deleted_at timestamptz;
alter table public.user_progress add column if not exists deleted_at timestamptz;

-- 5. Non-empty Required Fields Checks (NOT VALID so existing rows don't break, enforced on new writes)
alter table public.payment_requests drop constraint if exists chk_pr_email_nonempty;
alter table public.payment_requests add constraint chk_pr_email_nonempty check (length(trim(email)) > 0) not valid;
alter table public.payment_requests drop constraint if exists chk_pr_trx_nonempty;
alter table public.payment_requests add constraint chk_pr_trx_nonempty check (length(trim(trx_id)) > 0) not valid;
alter table public.payment_requests drop constraint if exists chk_pr_method_nonempty;
alter table public.payment_requests add constraint chk_pr_method_nonempty check (length(trim(method)) > 0) not valid;
alter table public.sms_logs drop constraint if exists chk_sms_trx_nonempty;
alter table public.sms_logs add constraint chk_sms_trx_nonempty check (length(trim(trx_id)) > 0) not valid;
alter table public.coupons drop constraint if exists chk_coupon_code_nonempty;
alter table public.coupons add constraint chk_coupon_code_nonempty check (length(trim(code)) > 0) not valid;

-- 6. Missing Foreign Keys
do $$ begin
  if not exists (select 1 from pg_constraint where conname = 'fk_analytics_user') then
    alter table public.analytics_events add constraint fk_analytics_user foreign key (user_id) references auth.users(id) on delete set null not valid;
  end if;
  if not exists (select 1 from pg_constraint where conname = 'fk_payment_coupon') then
    alter table public.payment_requests add constraint fk_payment_coupon foreign key (coupon_code) references public.coupons(code) on delete set null not valid;
  end if;
end $$;

-- 7. IDOR Hardening: Restrict challenge_players read to room participants/host, and hide stranger full_name in tora_user_card
drop policy if exists "Auth read challenge players" on public.challenge_players;
create policy "Participants read challenge players" on public.challenge_players for select using (
  auth.uid() = user_id
  or exists(select 1 from public.challenge_rooms r where r.code = room_code and r.host_id = auth.uid())
  or exists(select 1 from public.challenge_players cp where cp.room_code = challenge_players.room_code and cp.user_id = auth.uid())
);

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
select p.user_id, left(coalesce(p.username,''),24),
  case when p.user_id = auth.uid() or exists(select 1 from rel where status = 'accepted') then left(coalesce(p.full_name,''),60) else '' end,
  left(p.avatar_url,80000),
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

commit;
