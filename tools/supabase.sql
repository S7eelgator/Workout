-- Cloud sync for the workout pages. Paste into Supabase > SQL Editor and click Run.
-- The table is closed to the public key; the pages can only read or write one log at a time
-- through the two functions below, and only if they know that log's long random code.

create table if not exists public.workout_logs (
  code text primary key check (char_length(code) between 24 and 64),
  plan text not null,
  data jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);

alter table public.workout_logs enable row level security;
revoke all on public.workout_logs from anon, authenticated;

create or replace function public.get_log(p_code text)
returns jsonb
language sql
security definer
set search_path = public
as $$
  select jsonb_build_object('data', data, 'updated_at', updated_at)
  from workout_logs
  where code = p_code and char_length(p_code) >= 24;
$$;

create or replace function public.save_log(p_code text, p_plan text, p_data jsonb)
returns timestamptz
language plpgsql
security definer
set search_path = public
as $$
declare
  t timestamptz := now();
begin
  if char_length(p_code) < 24 or char_length(p_code) > 64 then
    raise exception 'invalid code';
  end if;
  if pg_column_size(p_data) > 1000000 then
    raise exception 'log too large';
  end if;
  insert into workout_logs (code, plan, data, updated_at)
  values (p_code, left(p_plan, 40), p_data, t)
  on conflict (code) do update
    set data = excluded.data, plan = excluded.plan, updated_at = t;
  return t;
end;
$$;

revoke all on function public.get_log(text) from public;
revoke all on function public.save_log(text, text, jsonb) from public;
grant execute on function public.get_log(text) to anon;
grant execute on function public.save_log(text, text, jsonb) to anon;
