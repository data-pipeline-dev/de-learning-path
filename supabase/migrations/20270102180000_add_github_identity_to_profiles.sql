-- Store a verified GitHub identity for each student.
-- Values are written only by the trusted sync-github-identity Edge Function.
ALTER TABLE public.profiles
  ADD COLUMN IF NOT EXISTS github_user_id text,
  ADD COLUMN IF NOT EXISTS github_username text,
  ADD COLUMN IF NOT EXISTS github_linked_at timestamptz;

CREATE UNIQUE INDEX IF NOT EXISTS profiles_github_user_id_uidx
  ON public.profiles (github_user_id)
  WHERE github_user_id IS NOT NULL;

COMMENT ON COLUMN public.profiles.github_user_id IS
  'Immutable GitHub account ID returned by the verified GitHub OAuth identity.';
COMMENT ON COLUMN public.profiles.github_username IS
  'Current GitHub login from the verified GitHub OAuth identity; may change over time.';
COMMENT ON COLUMN public.profiles.github_linked_at IS
  'Timestamp when the GitHub identity was last synchronized by the trusted Edge Function.';
