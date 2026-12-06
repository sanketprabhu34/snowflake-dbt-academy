-- Apply in Supabase SQL Editor or use supabase/migrations/202612060001_learner_progress.sql
create table if not exists public.learner_progress (
  user_id uuid primary key references auth.users(id) on delete cascade,
  completed_modules integer[] not null default '{}',
  updated_at timestamptz not null default now()
);
alter table public.learner_progress enable row level security;
drop policy if exists "Learners can read their own progress" on public.learner_progress;
create policy "Learners can read their own progress" on public.learner_progress
for select to authenticated using ((select auth.uid()) = user_id);
drop policy if exists "Learners can insert their own progress" on public.learner_progress;
create policy "Learners can insert their own progress" on public.learner_progress
for insert to authenticated with check ((select auth.uid()) = user_id);
drop policy if exists "Learners can update their own progress" on public.learner_progress;
create policy "Learners can update their own progress" on public.learner_progress
for update to authenticated using ((select auth.uid()) = user_id)
with check ((select auth.uid()) = user_id);
grant select, insert, update on public.learner_progress to authenticated;
