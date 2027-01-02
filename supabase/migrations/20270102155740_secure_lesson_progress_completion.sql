-- Prevent students from changing authoritative lesson completion state.
-- Only the trusted GitHub merge workflow may grant completion in a future iteration.

REVOKE UPDATE ON TABLE public.lesson_progress FROM authenticated;
GRANT UPDATE (last_activity_at, progress_data)
  ON TABLE public.lesson_progress TO authenticated;

DROP POLICY IF EXISTS "Approved students insert own progress" ON public.lesson_progress;
CREATE POLICY "Approved students insert own incomplete progress"
ON public.lesson_progress
FOR INSERT
TO authenticated
WITH CHECK (
  user_id = (SELECT auth.uid())
  AND status = 'in_progress'
  AND completed_at IS NULL
  AND EXISTS (
    SELECT 1
    FROM public.profiles p
    WHERE p.id = (SELECT auth.uid())
      AND p.role = 'student'
      AND p.approval_status = 'approved'
  )
);

-- Reset legacy completion flags while preserving activity records.
UPDATE public.lesson_progress
SET status = 'in_progress',
    completed_at = NULL
WHERE status = 'completed';
