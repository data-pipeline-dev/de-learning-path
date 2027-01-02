create table public.assignments (
  id uuid primary key default gen_random_uuid(),
  title text not null check (char_length(btrim(title)) between 3 and 160),
  description text not null check (char_length(btrim(description)) between 1 and 12000),
  module_number smallint not null check (module_number between 1 and 12),
  due_at timestamptz,
  status text not null default 'draft'
    check (status in ('draft', 'published', 'archived')),
  created_by uuid not null references auth.users(id) on delete restrict,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table public.assignment_submissions (
  id uuid primary key default gen_random_uuid(),
  assignment_id uuid not null references public.assignments(id) on delete cascade,
  student_id uuid not null references auth.users(id) on delete cascade,
  response_text text not null default ''
    check (char_length(response_text) <= 12000),
  submission_url text
    check (submission_url is null or (char_length(submission_url) <= 2048 and submission_url ~* '^https?://')),
  submitted_at timestamptz not null default now(),
  created_at timestamptz not null default now(),
  check (char_length(btrim(response_text)) > 0 or submission_url is not null)
);

create table public.assignment_reviews (
  id uuid primary key default gen_random_uuid(),
  submission_id uuid not null unique
    references public.assignment_submissions(id) on delete cascade,
  reviewer_id uuid not null references auth.users(id) on delete restrict,
  decision text not null check (decision in ('graded', 'revision_requested')),
  score numeric(5,2) check (score is null or score between 0 and 100),
  feedback text not null default '' check (char_length(feedback) <= 5000),
  reviewed_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  check (decision <> 'graded' or score is not null)
);

create index assignments_status_module_idx
  on public.assignments (status, module_number);
create index assignment_submissions_assignment_idx
  on public.assignment_submissions (assignment_id, submitted_at desc);
create index assignment_submissions_student_idx
  on public.assignment_submissions (student_id, submitted_at desc);

alter table public.assignments enable row level security;
alter table public.assignment_submissions enable row level security;
alter table public.assignment_reviews enable row level security;

revoke all on public.assignments, public.assignment_submissions, public.assignment_reviews
  from anon, authenticated;
grant select, insert, update, delete on public.assignments to authenticated;
grant select, insert on public.assignment_submissions to authenticated;
grant select, insert, update on public.assignment_reviews to authenticated;
grant all on public.assignments, public.assignment_submissions, public.assignment_reviews
  to service_role;

create policy "Approved students read published assignments or mentor reads all"
on public.assignments for select to authenticated
using (
  private.is_approved_mentor()
  or (
    status = 'published'
    and exists (
      select 1 from public.profiles p
      where p.id = (select auth.uid())
        and p.role = 'student'
        and p.approval_status = 'approved'
    )
  )
);

create policy "Approved mentor creates assignments"
on public.assignments for insert to authenticated
with check (private.is_approved_mentor() and created_by = (select auth.uid()));

create policy "Approved mentor updates assignments"
on public.assignments for update to authenticated
using (private.is_approved_mentor())
with check (private.is_approved_mentor());

create policy "Approved mentor deletes assignments"
on public.assignments for delete to authenticated
using (private.is_approved_mentor());

create policy "Students read own submissions or mentor reads all"
on public.assignment_submissions for select to authenticated
using (
  private.is_approved_mentor()
  or (
    student_id = (select auth.uid())
    and exists (
      select 1 from public.profiles p
      where p.id = (select auth.uid())
        and p.role = 'student'
        and p.approval_status = 'approved'
    )
  )
);

create policy "Approved students submit to published assignments"
on public.assignment_submissions for insert to authenticated
with check (
  student_id = (select auth.uid())
  and exists (
    select 1 from public.profiles p
    where p.id = (select auth.uid())
      and p.role = 'student'
      and p.approval_status = 'approved'
  )
  and exists (
    select 1 from public.assignments a
    where a.id = assignment_id and a.status = 'published'
  )
);

create policy "Students read own reviews or mentor reads all"
on public.assignment_reviews for select to authenticated
using (
  private.is_approved_mentor()
  or exists (
    select 1
    from public.assignment_submissions s
    join public.profiles p on p.id = s.student_id
    where s.id = submission_id
      and s.student_id = (select auth.uid())
      and p.role = 'student'
      and p.approval_status = 'approved'
  )
);

create policy "Approved mentor creates reviews"
on public.assignment_reviews for insert to authenticated
with check (private.is_approved_mentor() and reviewer_id = (select auth.uid()));

create policy "Approved mentor updates reviews"
on public.assignment_reviews for update to authenticated
using (private.is_approved_mentor())
with check (private.is_approved_mentor() and reviewer_id = (select auth.uid()));

comment on table public.assignments is 'Mentor-created homework assignments for course modules.';
comment on table public.assignment_submissions is 'Student homework submissions. Students can insert and read only their own submissions.';
comment on table public.assignment_reviews is 'Mentor-only grading and feedback, readable by the owner of the related submission.';
