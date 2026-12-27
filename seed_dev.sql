-- Fake Seed Data for Dev / Staging Supabase Project ONLY (never run on live!)
insert into public.site_config (id, price, bkash_number, nagad_number, announcement, maintenance_mode, free_mock_limit)
values (1, 299, '01700000000', '01800000000', 'DEV STAGING MODE', false, 2)
on conflict (id) do update set announcement = excluded.announcement;

insert into public.coupons (code, discount_type, discount_value, max_uses, active)
values
  ('DEVTEST50', 'percent', 50, 100, true),
  ('DEVFLAT100', 'flat', 100, 50, true)
on conflict (code) do nothing;

insert into public.analytics_events (event_type, mock_id, user_id)
values
  ('page_view', null, null),
  ('mock_start', 'm01', null);
