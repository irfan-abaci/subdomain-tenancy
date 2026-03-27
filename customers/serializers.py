from django.utils.text import slugify
from rest_framework import serializers

from .models import Client


class ClientCreateSerializer(serializers.ModelSerializer):
    admin_email = serializers.EmailField(write_only=True)

    class Meta:
        model = Client
        fields = ["name", "email_domain", "admin_email"]

    def validate_email_domain(self, value: str) -> str:
        return value.strip().lower()

    def validate(self, attrs):
        email_domain = attrs["email_domain"]
        admin_email = attrs["admin_email"].strip().lower()
        if not admin_email.endswith(f"@{email_domain}"):
            raise serializers.ValidationError(
                {"admin_email": "Email must belong to the same email_domain."}
            )
        return attrs

    def create(self, validated_data):
        email_domain = validated_data["email_domain"]
        left_label = email_domain.split(".")[0]
        base_schema = slugify(left_label).replace("-", "")
        if not base_schema:
            raise serializers.ValidationError(
                {"email_domain": "Could not derive a valid schema from domain."}
            )

        schema_name = base_schema
        counter = 2
        while Client.objects.filter(schema_name=schema_name).exists():
            schema_name = f"{base_schema}{counter}"
            counter += 1

        return Client.objects.create(
            name=validated_data["name"],
            email_domain=email_domain,
            schema_name=schema_name,
        )
