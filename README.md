# Snowflake & dbt Academy

A free, static, step-by-step course website plus a starter dbt project and Streamlit dashboard.

## Quick start
1. Open `index.html` in a browser.
2. Start at Module 01 and work through the 12 modules.
3. Run `project/sql_setup.sql` in a Snowflake worksheet to create the sample retail data.
4. Copy the project folder into your local dbt project or merge its files into a project created with `dbt init`.
5. Configure your local dbt profile using `project/profiles.example.yml` as a reference. The starter target builds into `RETAIL_ANALYTICS.MARTS` so the dashboard query matches. Keep real credentials outside Git.
6. Run `dbt debug`, then `dbt deps`, then `dbt build`.
7. Deploy `streamlit_app/streamlit_app.py` locally or to Streamlit Community Cloud after configuring secrets.

## Version note
The course's December 2026 baseline treats dbt v2 as the current generation. The official v2 install path is `python -m pip install dbt`; supported adapters, including Snowflake, ship with dbt v2, so a separate adapter install is normally unnecessary. dbt v1 (Python-based) and dbt OSS have different installation/runtime details. Check official dbt docs and Snowflake adapter compatibility before pinning a runtime. Some sample syntax (including test YAML, packages and adapter capabilities) may need adjustment for the exact dbt distribution/version you choose.

## Free hosting
### Static course site: GitHub Pages
- Create a public GitHub repository.
- Upload `index.html` to the repository root.
- Go to Settings -> Pages.
- Select Deploy from a branch, branch `main`, folder `/(root)`, and Save.
- Use the published URL displayed by GitHub Pages.

### Streamlit dashboard: Streamlit Community Cloud
- Push the `streamlit_app` folder to GitHub.
- Deploy it through Streamlit Community Cloud.
- Add Snowflake connection values in the app's Secrets settings using the structure in `secrets.example.toml`.
- Never commit credentials.
- The Streamlit host may be free, but Snowflake compute is separate. Snowflake trial accounts are time- and credit-limited; the dashboard will not remain connected for free indefinitely unless you use an eligible ongoing Snowflake account/plan.

### Streamlit in Snowflake
For the Snowflake-native app requested in this course, deploy `streamlit_app/streamlit_app_snowflake.py` from Snowsight Workspaces → Add new → Streamlit app. It uses `get_active_session()` and reads the mart with the app execution context. It still uses Snowflake account resources and is not a permanently free public hosting plan. The `streamlit_app.py` file is the separate Community Cloud/local variant that uses `st.connection()` and app secrets.

## Important
- This is an independent educational project, not affiliated with dbt Labs or Snowflake.
- The static site stores lesson progress in browser localStorage only.
- Do not put secrets, personal data or production credentials in the public repository.
- The sample generator is intended for learning, not production data generation.
