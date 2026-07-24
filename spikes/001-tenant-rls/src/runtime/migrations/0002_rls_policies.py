from django.db import migrations


RLS_SQL = r"""
-- SPK-001: runtime role, SECURITY DEFINER resolvers, RLS policies, and DB-level tenant integrity.
-- The Docker init script creates phase0_owner and phase0_runtime before migrations run.

REVOKE ALL ON TABLE identity_tenant, identity_membership FROM phase0_runtime;
GRANT SELECT ON TABLE django_migrations TO phase0_runtime;
GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE catalog_application, runtime_record TO phase0_runtime;

CREATE OR REPLACE FUNCTION phase0_current_tenant_id()
RETURNS uuid
LANGUAGE sql
STABLE
PARALLEL SAFE
AS $$
    SELECT NULLIF(current_setting('app.tenant_id', true), '')::uuid
$$;

REVOKE ALL ON FUNCTION phase0_current_tenant_id() FROM PUBLIC;
GRANT EXECUTE ON FUNCTION phase0_current_tenant_id() TO phase0_runtime;

CREATE OR REPLACE FUNCTION phase0_resolve_membership(
    p_principal_id uuid,
    p_tenant_slug text
)
RETURNS TABLE (tenant_id uuid, membership_id uuid)
LANGUAGE sql
STABLE
SECURITY DEFINER
SET search_path = pg_catalog, public
AS $$
    SELECT tenant_row.id, membership_row.id
      FROM public.identity_membership AS membership_row
      JOIN public.identity_tenant AS tenant_row
        ON tenant_row.id = membership_row.tenant_id
     WHERE membership_row.principal_id = p_principal_id
       AND tenant_row.slug = p_tenant_slug
       AND membership_row.is_active IS TRUE
       AND tenant_row.is_active IS TRUE
     LIMIT 1
$$;

REVOKE ALL ON FUNCTION phase0_resolve_membership(uuid, text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION phase0_resolve_membership(uuid, text) TO phase0_runtime;

CREATE OR REPLACE FUNCTION phase0_validate_membership(
    p_principal_id uuid,
    p_tenant_id uuid,
    p_membership_id uuid
)
RETURNS boolean
LANGUAGE sql
STABLE
SECURITY DEFINER
SET search_path = pg_catalog, public
AS $$
    SELECT EXISTS (
        SELECT 1
          FROM public.identity_membership AS membership_row
          JOIN public.identity_tenant AS tenant_row
            ON tenant_row.id = membership_row.tenant_id
         WHERE membership_row.id = p_membership_id
           AND membership_row.principal_id = p_principal_id
           AND membership_row.tenant_id = p_tenant_id
           AND membership_row.is_active IS TRUE
           AND tenant_row.is_active IS TRUE
    )
$$;

REVOKE ALL ON FUNCTION phase0_validate_membership(uuid, uuid, uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION phase0_validate_membership(uuid, uuid, uuid) TO phase0_runtime;

ALTER TABLE catalog_application ENABLE ROW LEVEL SECURITY;
ALTER TABLE catalog_application FORCE ROW LEVEL SECURITY;

CREATE POLICY application_select_tenant ON catalog_application
    FOR SELECT TO phase0_runtime
    USING (tenant_id = phase0_current_tenant_id());

CREATE POLICY application_insert_tenant ON catalog_application
    FOR INSERT TO phase0_runtime
    WITH CHECK (tenant_id = phase0_current_tenant_id());

CREATE POLICY application_update_tenant ON catalog_application
    FOR UPDATE TO phase0_runtime
    USING (tenant_id = phase0_current_tenant_id())
    WITH CHECK (tenant_id = phase0_current_tenant_id());

CREATE POLICY application_delete_tenant ON catalog_application
    FOR DELETE TO phase0_runtime
    USING (tenant_id = phase0_current_tenant_id());

ALTER TABLE runtime_record ENABLE ROW LEVEL SECURITY;
ALTER TABLE runtime_record FORCE ROW LEVEL SECURITY;

CREATE POLICY record_select_tenant ON runtime_record
    FOR SELECT TO phase0_runtime
    USING (tenant_id = phase0_current_tenant_id());

CREATE POLICY record_insert_tenant ON runtime_record
    FOR INSERT TO phase0_runtime
    WITH CHECK (tenant_id = phase0_current_tenant_id());

CREATE POLICY record_update_tenant ON runtime_record
    FOR UPDATE TO phase0_runtime
    USING (tenant_id = phase0_current_tenant_id())
    WITH CHECK (tenant_id = phase0_current_tenant_id());

CREATE POLICY record_delete_tenant ON runtime_record
    FOR DELETE TO phase0_runtime
    USING (tenant_id = phase0_current_tenant_id());

ALTER TABLE runtime_record
    ADD CONSTRAINT record_tenant_application_fk
    FOREIGN KEY (tenant_id, application_id)
    REFERENCES catalog_application (tenant_id, id)
    DEFERRABLE INITIALLY IMMEDIATE;
"""

REVERSE_SQL = r"""
ALTER TABLE runtime_record DROP CONSTRAINT IF EXISTS record_tenant_application_fk;

DROP POLICY IF EXISTS record_delete_tenant ON runtime_record;
DROP POLICY IF EXISTS record_update_tenant ON runtime_record;
DROP POLICY IF EXISTS record_insert_tenant ON runtime_record;
DROP POLICY IF EXISTS record_select_tenant ON runtime_record;
ALTER TABLE runtime_record NO FORCE ROW LEVEL SECURITY;
ALTER TABLE runtime_record DISABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS application_delete_tenant ON catalog_application;
DROP POLICY IF EXISTS application_update_tenant ON catalog_application;
DROP POLICY IF EXISTS application_insert_tenant ON catalog_application;
DROP POLICY IF EXISTS application_select_tenant ON catalog_application;
ALTER TABLE catalog_application NO FORCE ROW LEVEL SECURITY;
ALTER TABLE catalog_application DISABLE ROW LEVEL SECURITY;

DROP FUNCTION IF EXISTS phase0_validate_membership(uuid, uuid, uuid);
DROP FUNCTION IF EXISTS phase0_resolve_membership(uuid, text);
DROP FUNCTION IF EXISTS phase0_current_tenant_id();

REVOKE SELECT, INSERT, UPDATE, DELETE ON TABLE catalog_application, runtime_record FROM phase0_runtime;
REVOKE SELECT ON TABLE django_migrations FROM phase0_runtime;
"""


class Migration(migrations.Migration):
    dependencies = [("runtime", "0001_initial")]

    operations = [migrations.RunSQL(RLS_SQL, reverse_sql=REVERSE_SQL)]
