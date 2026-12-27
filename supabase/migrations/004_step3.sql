-- Run once in Supabase SQL Editor to support sender_phone matching and non-blocking pending TrxIDs
alter table public.payment_requests drop constraint if exists payment_requests_trx_id_key;
alter table public.payment_requests add column if not exists sender_phone text not null default '';
create unique index if not exists payment_requests_approved_trx_uidx on public.payment_requests(trx_id) where status = 'approved';
alter table public.sms_logs add column if not exists sender_phone text not null default '';
