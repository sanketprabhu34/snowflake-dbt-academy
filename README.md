# Snowflake & dbt Academy

A free, hands-on learning site for Snowflake data engineers. Learners progress from data-warehouse and ELT fundamentals to a dbt-powered retail data mart and Streamlit reporting dashboard.

## Included
- `index.html` — responsive 12-module course with labs, quizzes and completion tracking.
- `auth.js` — GitHub OAuth sign-in through Supabase Auth and cloud progress sync.
- `supabase-config.js` — public Supabase URL/key placeholders; fill only with publishable/anon values.
- `supabase_schema.sql` and `supabase/migrations/` — per-learner progress table protected by RLS.
- `SETUP_AUTH.md` — full GitHub OAuth and Supabase setup.
- `project/` — Snowflake sample-data SQL and dbt project starter.
- `streamlit_app/` — Streamlit Community Cloud/local and Streamlit-in-Snowflake apps.
- `.github/workflows/pages.yml` — deploys the static site to GitHub Pages on pushes to main.

## Run locally
```bash
python3 -m http.server 8000
```
Open http://localhost:8000/.

## Publish
In repository Settings -> Pages, select **GitHub Actions** as the build source. The workflow deploys the repository root. Expected URL: https://sanketprabhu34.github.io/snowflake-dbt-academy/.

## Enable GitHub login
Follow `SETUP_AUTH.md`. You must create a Supabase project and GitHub OAuth App, enable GitHub in Supabase, apply the SQL schema, and fill in the two public values in `supabase-config.js`. OAuth client secrets and service_role keys must never be committed.

## Snowflake/dbt
Run `project/sql_setup.sql` in a Snowflake worksheet. Configure a local dbt profile using `project/profiles.example.yml` and run `dbt debug`, `dbt deps`, `dbt parse`, `dbt build`. Check official docs for exact version and adapter compatibility.

Snowflake compute is separate from free static-site hosting. Trial credits/time limits apply. Independent educational project, not affiliated with dbt Labs or Snowflake.
