
from __future__ import annotations

import uuid

from django.db import models


class Tenant(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    slug = models.SlugField(max_length=80, unique=True)
    name = models.CharField(max_length=160)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "identity_tenant"


class Membership(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE, related_name="memberships")
    principal_id = models.UUIDField()
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "identity_membership"
        constraints = [
            models.UniqueConstraint(
                fields=("tenant", "principal_id"), name="membership_tenant_principal_uniq"
            )
        ]
        indexes = [models.Index(fields=("principal_id", "tenant"), name="membership_lookup_idx")]


class Application(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE, related_name="applications")
    key = models.SlugField(max_length=80)
    name = models.CharField(max_length=160)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "catalog_application"
        constraints = [
            models.UniqueConstraint(fields=("tenant", "key"), name="application_tenant_key_uniq"),
            models.UniqueConstraint(fields=("tenant", "id"), name="application_tenant_id_uniq"),
        ]
