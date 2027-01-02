-- Called It (European Football theme: predictions about European football matches & clubs)
-- Run this whole file once in the Supabase SQL Editor.

-- 1. Create the table. team is the extra theme column.
create table public.predictions (
    id           bigint generated always as identity primary key,
    prediction   text not null check (length(trim(prediction)) > 0),
    confidence   integer not null check (confidence between 50 and 100),
    check_date   date not null,
    outcome      text not null default 'pending'
                 check (outcome in ('pending', 'right', 'wrong')),
    ai_challenge text,
    created_at   timestamptz not null default now(),
    team         text not null check (length(trim(team)) > 0)
);

-- 2. Give the backend access (the secret key uses the service_role).
alter table public.predictions enable row level security;
grant select, insert, update, delete on public.predictions to service_role;

-- 3. Insert 3 predictions (European football, featuring FC Barcelona).
insert into public.predictions (prediction, confidence, check_date, team)
values
    ('Barcelona will keep a clean sheet in their next La Liga match', 75, '2027-01-03', 'Barcelona'),
    ('Real Madrid will score in both halves of their next league game', 70, '2027-01-05', 'Real Madrid'),
    ('Arsenal will win by at least two goals in the Premier League', 65, '2027-01-07', 'Arsenal');

-- 4. Read them back.
select * from public.predictions order by id;
