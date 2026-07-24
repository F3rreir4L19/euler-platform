
from __future__ import annotations

import uuid

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [("control_plane", "0001_initial")]

    operations = [
        migrations.CreateModel(
            name="RuntimeRecord",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("data", models.JSONField(default=dict)),
                ("version", models.PositiveBigIntegerField(default=1)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                (
                    "application",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.PROTECT,
                        related_name="runtime_records",
                        to="control_plane.application",
                    ),
                ),
                (
                    "tenant",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.PROTECT,
                        related_name="runtime_records",
                        to="control_plane.tenant",
                    ),
                ),
            ],
            options={"db_table": "runtime_record"},
        ),
        migrations.AddIndex(
            model_name="runtimerecord",
            index=models.Index(
                fields=["tenant", "application", "id"], name="record_tenant_app_idx"
            ),
        ),
    ]
