# ToraGo Disaster Recovery & Backup Runbook

## 1. Daily Automatic Backups
- Workflow: `.github/workflows/nightly-backup.yml` (runs every night at 02:00 UTC).
- Setup required once: Add GitHub Repository Secret `SUPABASE_DB_URL` (Postgres connection string from Supabase Dashboard -> Settings -> Database).

## 2. Restore Test (On a Copy — Never on Live!)
1. Download the latest `.dump` artifact from GitHub Actions (`Nightly Supabase Backup`).
2. Create a separate **Staging/Copy** Supabase project.
3. Run:
   ```bash
   pg_restore --no-owner --no-privileges --clean --if-exists -d "$STAGING_DB_URL" torago-YYYY-MM-DD.dump
   ```
4. Verify row counts in `user_profiles`, `subscriptions`, `payment_requests`, and `user_progress`.

## 3. Full Database Rebuild Plan (If DB Is Completely Destroyed)
1. Create a new Supabase project and note its `SUPABASE_URL`, `anon` key, and `service_role` key.
2. Run all ordered migrations in `supabase/migrations/` (`001` through `007`) in order.
3. Restore latest `.dump` (if available) using `pg_restore` above; if no dump exists, `site_config` defaults are recreated automatically by `002_step2.sql`.
4. Update `SUPABASE_URL` in `wrangler.jsonc` & `index.html`, then set Worker secrets:
   ```bash
   npx wrangler secret put SUPABASE_URL
   npx wrangler secret put SUPABASE_SERVICE_ROLE_KEY
   npx wrangler secret put TELEGRAM_BOT_TOKEN
   npx wrangler secret put TELEGRAM_WEBHOOK_SECRET
   npx wrangler secret put SMS_WEBHOOK_SECRET
   ```
5. Deploy Worker + Pages: `python3 build_dist.py --media-base <R2-URL> && npx wrangler deploy`.
