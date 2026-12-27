create table if not exists public.coupons (
  code text primary key,
  discount_type text not null check (discount_type in ('percent', 'flat')),
  discount_value integer not null check (discount_value > 0),
  max_uses integer not null default 10,
  used_count integer not null default 0,
  active boolean not null default true,
  created_at timestamptz not null default now()
);

alter table public.coupons enable row level security;

create policy "Anyone can read active coupons"
  on public.coupons for select
  using (active = true);

create table if not exists public.payment_requests (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  email text not null,
  full_name text not null default '',
  method text not null,
  trx_id text not null unique,
  amount integer not null,
  coupon_code text,
  status text not null default 'pending' check (status in ('pending', 'approved', 'rejected', 'revoked')),
  created_at timestamptz not null default now()
);

alter table public.payment_requests enable row level security;

create policy "Users can view own payment requests"
  on public.payment_requests for select
  using (auth.uid() = user_id);

create table if not exists public.sms_logs (
  id uuid primary key default gen_random_uuid(),
  method text not null,
  trx_id text not null unique,
  amount integer not null,
  raw_text text not null default '',
  used boolean not null default false,
  created_at timestamptz not null default now()
);

alter table public.sms_logs enable row level security;

create table if not exists public.analytics_events (
  id bigint generated always as identity primary key,
  event_type text not null,
  mock_id text,
  user_id uuid,
  created_at timestamptz not null default now()
);

alter table public.analytics_events enable row level security;

create table if not exists public.site_config (
  id integer primary key default 1,
  price integer not null default 299,
  bkash_number text not null default '01XXXXXXXXX',
  nagad_number text not null default '01XXXXXXXXX',
  announcement text not null default '',
  maintenance_mode boolean not null default false,
  free_mock_limit integer not null default 2,
  updated_at timestamptz not null default now()
);

insert into public.site_config (id) values (1) on conflict (id) do nothing;

alter table public.site_config enable row level security;

create policy "Anyone can read site_config"
  on public.site_config for select
  using (true);
