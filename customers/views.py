from django.http import HttpResponse
from django_tenants.utils import get_public_schema_name
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import ClientCreateSerializer


def signup_landing(request):
    host = request.GET.get("unregistered_host", "")
    extra = f" (unregistered host: {host})" if host else ""
    body = (
        "<h1>Sign up</h1>"
        "<p>Register your organization via the API on this public host:</p>"
        "<pre>POST /api/public/clients/</pre>"
        f"<p>{extra}</p>"
    )
    return HttpResponse(body)


class ClientCreateAPIView(APIView):
    def post(self, request):
        tenant = getattr(request, "tenant", None)
        if tenant and tenant.schema_name != get_public_schema_name():
            return Response(
                {"detail": "Client creation is allowed only on the public domain."},
                status=status.HTTP_403_FORBIDDEN,
            )

        serializer = ClientCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        client = serializer.save()
        return Response(
            {
                "id": client.id,
                "name": client.name,
                "schema_name": client.schema_name,
                "email_domain": client.email_domain,
            },
            status=status.HTTP_201_CREATED,
        )
