create table if not exists public.challenge_rooms (
code text primary key,
host_id uuid not null references auth.users(id) on delete cascade,
mock_id text not null,
mock_title text not null,
is_paid_mock boolean not null default false,
status text not null default 'waiting' check (status in ('waiting','started','finished')),
started_at timestamptz,
created_at timestamptz not null default now()
);
alter table public.challenge_rooms enable row level security;
drop policy if exists "Auth read challenge rooms" on public.challenge_rooms;
create policy "Auth read challenge rooms" on public.challenge_rooms for select using (auth.uid() is not null);
drop policy if exists "Pro create challenge room" on public.challenge_rooms;
create policy "Pro create challenge room" on public.challenge_rooms for insert
  with check (auth.uid() = host_id and exists(select 1 from public.subscriptions s where s.user_id = auth.uid() and s.status = 'active' and (s.expires_at is null or s.expires_at > now())));
drop policy if exists "Host update challenge room" on public.challenge_rooms;
create policy "Host update challenge room" on public.challenge_rooms for update using (auth.uid() = host_id);

create table if not exists public.challenge_players (
room_code text not null references public.challenge_rooms(code) on delete cascade,
user_id uuid not null references auth.users(id) on delete cascade,
username text not null default '',
is_pro boolean not null default false,
q_done integer not null default 0,
q_total integer not null default 0,
score integer not null default 0,
sec_scores jsonb not null default '[]'::jsonb,
finished boolean not null default false,
finished_at timestamptz,
primary key (room_code, user_id)
);
alter table public.challenge_players enable row level security;
drop policy if exists "Auth read challenge players" on public.challenge_players;
create policy "Auth read challenge players" on public.challenge_players for select using (auth.uid() is not null);
drop policy if exists "Join challenge self" on public.challenge_players;
create policy "Join challenge self" on public.challenge_players for insert with check (auth.uid() = user_id);
drop policy if exists "Update own challenge progress" on public.challenge_players;
create policy "Update own challenge progress" on public.challenge_players for update using (auth.uid() = user_id);
drop policy if exists "Host or self remove challenge player" on public.challenge_players;
create policy "Host or self remove challenge player" on public.challenge_players for delete
  using (auth.uid() = user_id or exists(select 1 from public.challenge_rooms r where r.code = room_code and r.host_id = auth.uid()));
