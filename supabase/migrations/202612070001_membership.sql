-- Ditoman member beta. Never apply this to an unreviewed production database.
-- Auth users/contact identifiers live in Supabase Auth, not the public Git repository.
create schema if not exists extensions;
create extension if not exists pgcrypto with schema extensions;

create table public.member_newsletter_events (
  id bigint generated always as identity primary key,
  user_id uuid not null references auth.users(id) on delete cascade,
  opted_in boolean not null,
  email_hash text,
  policy_version text not null,
  recorded_at timestamptz not null default now(),
  check (not opted_in or email_hash is not null)
);
create index member_newsletter_events_user_idx on public.member_newsletter_events (user_id,id desc);
alter table public.member_newsletter_events enable row level security;
revoke all on public.member_newsletter_events from anon, authenticated;
-- Only the functions below are exposed; consent cannot be edited or backdated by clients.
create or replace function public.set_newsletter_email(p_opted_in boolean)
returns boolean language plpgsql security definer set search_path = '' as $$
declare
  uid uuid := auth.uid();
  email_value text;
  verified timestamptz;
begin
  if uid is null or p_opted_in is null then raise exception 'authentication required'; end if;
  select lower(trim(email)), email_confirmed_at into email_value, verified
    from auth.users where id = uid;
  if p_opted_in and (email_value is null or verified is null) then
    raise exception 'verified email required';
  end if;
  insert into public.member_newsletter_events(user_id, opted_in, email_hash, policy_version)
  values (uid,p_opted_in,case when p_opted_in then encode(extensions.digest(email_value,'sha256'),'hex') end,
    'newsletter-beta-2026-12-07');
  return p_opted_in;
end;
$$;
revoke all on function public.set_newsletter_email(boolean) from public, anon, authenticated;
grant execute on function public.set_newsletter_email(boolean) to authenticated;

create or replace function public.get_newsletter_email()
returns boolean language sql stable security definer set search_path = '' as $$
  select coalesce((
    select e.opted_in and u.email_confirmed_at is not null
      and e.email_hash = encode(extensions.digest(lower(trim(u.email)),'sha256'),'hex')
    from public.member_newsletter_events e join auth.users u on u.id = e.user_id
    where e.user_id=auth.uid() order by e.id desc limit 1
  ),false);
$$;
revoke all on function public.get_newsletter_email() from public, anon, authenticated;
grant execute on function public.get_newsletter_email() to authenticated;

-- Opt-in contact export is server-only; it is NOT a list of all registered users.
-- Use this only in the authorised admin workflow with export audit and access controls.
create or replace function public.export_opted_in_newsletter_emails()
returns table(email text, consent_at timestamptz, policy_version text)
language sql stable security definer set search_path = '' as $$
  select u.email::text,e.recorded_at,e.policy_version
  from (select distinct on (user_id) * from public.member_newsletter_events order by user_id,id desc) e
  join auth.users u on u.id=e.user_id
  where e.opted_in and u.email_confirmed_at is not null
    and e.email_hash=encode(extensions.digest(lower(trim(u.email)),'sha256'),'hex');
$$;
revoke all on function public.export_opted_in_newsletter_emails() from public, anon, authenticated;
grant execute on function public.export_opted_in_newsletter_emails() to service_role;

-- Atomic quota. Count provider attempts, not successful responses, to cap cost.
create table public.factcheck_daily_global (
  day date primary key,
  used integer not null default 0 check (used between 0 and 100)
);
create table public.factcheck_daily_member (
  day date not null,
  user_id uuid not null references auth.users(id) on delete cascade,
  used integer not null default 0 check (used between 0 and 3),
  primary key(day,user_id)
);
alter table public.factcheck_daily_global enable row level security;
alter table public.factcheck_daily_member enable row level security;
revoke all on public.factcheck_daily_global,public.factcheck_daily_member from anon,authenticated;
create or replace function public.reserve_factcheck_attempt(p_user_id uuid)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare
  d date := (now() at time zone 'UTC')::date;
  g integer;
  m integer;
begin
  if not exists(select 1 from auth.users where id=p_user_id and email_confirmed_at is not null) then
    return jsonb_build_object('allowed',false,'reason','unverified');
  end if;
  insert into public.factcheck_daily_global(day) values(d) on conflict do nothing;
  select used into g from public.factcheck_daily_global where day=d for update;
  if g>=100 then return jsonb_build_object('allowed',false,'reason','global_limit'); end if;
  insert into public.factcheck_daily_member(day,user_id) values(d,p_user_id) on conflict do nothing;
  select used into m from public.factcheck_daily_member where day=d and user_id=p_user_id for update;
  if m>=3 then return jsonb_build_object('allowed',false,'reason','member_limit'); end if;
  update public.factcheck_daily_global set used=used+1 where day=d;
  update public.factcheck_daily_member set used=used+1 where day=d and user_id=p_user_id;
  return jsonb_build_object('allowed',true,'remaining',2-m);
end;
$$;
revoke all on function public.reserve_factcheck_attempt(uuid) from public,anon,authenticated;
grant execute on function public.reserve_factcheck_attempt(uuid) to service_role;

-- Reward claims are deliberately not writable by users. Server-side grading, anti-abuse,
-- eligibility and atomic campaign cap must be implemented before enabling any new payout path.
create table public.member_reward_claims (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete restrict,
  campaign text not null,
  wallet_address text not null check (wallet_address ~ '^0x[0-9a-f]{40}$'),
  server_score smallint not null check (server_score between 0 and 10),
  state text not null default 'pending' check(state in ('pending','approved','rejected','paid')),
  created_at timestamptz not null default now(),
  unique(campaign,user_id), unique(campaign,wallet_address)
);
alter table public.member_reward_claims enable row level security;
revoke all on public.member_reward_claims from anon,authenticated;
grant select on public.member_reward_claims to authenticated;
create policy member_reads_own_reward_claim on public.member_reward_claims
  for select to authenticated using(auth.uid()=user_id);
