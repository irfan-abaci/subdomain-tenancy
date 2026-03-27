from django.db import models
from django_tenants.models import DomainMixin, TenantMixin


class Client(TenantMixin):
    """
    Stored in the public schema. schema_name is the PostgreSQL schema and should match
    the subdomain (e.g. business1 for business1.<TENANT_BASE_DOMAIN>).
    """

    name = models.CharField(max_length=255)
    email_domain = models.CharField(
        max_length=255,
        unique=True,
        db_index=True,
        help_text="Email domain for this tenant, e.g. business1.com (lowercase).",
    )

    auto_create_schema = True
    auto_drop_schema = False

    class Meta:
        ordering = ["schema_name"]

    def __str__(self):
        return f"{self.name} ({self.schema_name})"


class Domain(DomainMixin):
    pass
