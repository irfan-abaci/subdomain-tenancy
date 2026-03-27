from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
from django_tenants.utils import get_public_schema_name

from .models import Client, Domain


@receiver(post_save, sender=Client)
def ensure_primary_domain(sender, instance: Client, created: bool, **kwargs):
    """
    After a tenant row is created, map subdomain host to this tenant so middleware can resolve it.
    Skips the reserved public tenant (create its Domain via ensure_public_tenant).
    """
    if not created:
        return
    if instance.schema_name == get_public_schema_name():
        return
    base = getattr(settings, "TENANT_BASE_DOMAIN", "localhost")
    hostname = f"{instance.schema_name}.{base}"
    Domain.objects.get_or_create(
        domain=hostname,
        tenant=instance,
        defaults={"is_primary": True},
    )
