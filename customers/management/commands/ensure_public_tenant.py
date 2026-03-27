from django.conf import settings
from django.core.management.base import BaseCommand
from django.db import connection
from django_tenants.utils import get_public_schema_name

from customers.models import Client, Domain


class Command(BaseCommand):
    help = (
        "Create the django-tenants public tenant row and its primary domain if missing. "
        "Run once after: python manage.py migrate_schemas --shared"
    )

    def handle(self, *args, **options):
        connection.set_schema_to_public()
        public_name = get_public_schema_name()
        if Client.objects.filter(schema_name=public_name).exists():
            self.stdout.write(self.style.WARNING("Public tenant already exists."))
            return

        base = getattr(settings, "TENANT_BASE_DOMAIN", "localhost")
        tenant = Client(
            schema_name=public_name,
            name="Public",
            email_domain="public.internal",
        )
        tenant.save()

        Domain.objects.get_or_create(
            domain=base,
            tenant=tenant,
            defaults={"is_primary": True},
        )
        self.stdout.write(
            self.style.SUCCESS(
                "Public tenant created with primary domain %r (schema=%r)."
                % (base, public_name)
            )
        )
