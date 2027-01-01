-- Add student email to mentor-visible profiles.
-- Run this migration in the Supabase SQL Editor as a project administrator.

ALTER TABLE public.profiles
  ADD COLUMN IF NOT EXISTS email text;

-- Populate email when the existing profile-creation trigger inserts a profile.
CREATE OR REPLACE FUNCTION public.populate_profile_email_from_auth()
RETURNS trigger
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = ''
AS $function$
BEGIN
  SELECT u.email
    INTO NEW.email
    FROM auth.users AS u
   WHERE u.id = NEW.id;

  RETURN NEW;
END;
$function$;

DROP TRIGGER IF EXISTS populate_profile_email_before_insert ON public.profiles;

CREATE TRIGGER populate_profile_email_before_insert
BEFORE INSERT ON public.profiles
FOR EACH ROW
EXECUTE FUNCTION public.populate_profile_email_from_auth();

-- Keep the profile email synchronized if the user changes their auth email.
CREATE OR REPLACE FUNCTION public.sync_profile_email_from_auth()
RETURNS trigger
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = ''
AS $function$
BEGIN
  IF NEW.email IS DISTINCT FROM OLD.email THEN
    UPDATE public.profiles
       SET email = NEW.email
     WHERE id = NEW.id;
  END IF;

  RETURN NEW;
END;
$function$;

DROP TRIGGER IF EXISTS sync_profile_email_after_auth_update ON auth.users;

CREATE TRIGGER sync_profile_email_after_auth_update
AFTER UPDATE OF email ON auth.users
FOR EACH ROW
EXECUTE FUNCTION public.sync_profile_email_from_auth();

-- Backfill email for profiles that already exist.
UPDATE public.profiles AS p
   SET email = u.email
  FROM auth.users AS u
 WHERE u.id = p.id
   AND p.email IS DISTINCT FROM u.email;

-- Trigger functions are callable only through their triggers.
REVOKE ALL ON FUNCTION public.populate_profile_email_from_auth() FROM PUBLIC, anon, authenticated;
REVOKE ALL ON FUNCTION public.sync_profile_email_from_auth() FROM PUBLIC, anon, authenticated;
