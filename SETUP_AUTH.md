# GitHub learner sign-in setup

The website uses GitHub OAuth through Supabase Auth. Supabase stores per-user course completion; Row Level Security (RLS) ensures learners can access only their own row.

## 1. Create a Supabase project
Create a project at https://supabase.com/dashboard. In Project Settings -> API, copy the Project URL and the publishable key (or legacy anon key). Never expose the `service_role` key.

## 2. Create the progress table
Run `supabase_schema.sql` in Supabase SQL Editor, or apply the migration at `supabase/migrations/202612060001_learner_progress.sql`.

## 3. Create a GitHub OAuth App
In GitHub Settings -> Developer settings -> OAuth Apps -> New OAuth App:
- Application name: Snowflake & dbt Academy
- Homepage URL: https://sanketprabhu34.github.io/snowflake-dbt-academy/
- Authorization callback URL: copy the callback URL shown by Supabase under Authentication -> Sign In / Providers -> GitHub. It looks like https://YOUR_PROJECT_REF.supabase.co/auth/v1/callback.
Generate a Client Secret and keep it private.

## 4. Enable GitHub provider in Supabase
In Authentication -> Sign In / Providers -> GitHub, enable GitHub and enter the OAuth Client ID and Client Secret. The client secret stays in Supabase only.

## 5. Set redirect URLs
In Supabase Authentication -> URL Configuration:
- Site URL: https://sanketprabhu34.github.io/snowflake-dbt-academy/
- Add that URL to Redirect URLs.
- For local testing, add http://localhost:8000/**.

## 6. Configure the public website
Edit `supabase-config.js` and set:
- `ACADEMY_SUPABASE_URL` to your project URL
- `ACADEMY_SUPABASE_ANON_KEY` to your publishable/anon key

These two values are browser-visible by design. RLS is what protects user records. Never place the GitHub OAuth client secret or Supabase service_role key in this repository.

## 7. Test
Sign in with GitHub, mark a module complete, confirm a row appears in Supabase Table Editor -> learner_progress, then sign in from another browser to confirm progress follows the account.

Current scope: completed module indexes sync across devices. Quiz answers, lesson notes, certificates and admin analytics are not yet persisted.
