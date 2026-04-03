import json

from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from .models import Product
from .serializers import ProductSerializer


def _json_http_response(data, *, status=200):
    return HttpResponse(
        json.dumps(data, default=str),
        status=status,
        content_type="application/json; charset=utf-8",
    )


@csrf_exempt
@require_http_methods(["GET", "POST"])
def product_list_create(request):
    if request.method == "GET":
        serializer = ProductSerializer(Product.objects.all(), many=True)
        return _json_http_response(serializer.data)

    raw = request.body.decode() or "{}"
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return _json_http_response({"detail": "Invalid JSON"}, status=400)

    serializer = ProductSerializer(data=payload)
    if not serializer.is_valid():
        return _json_http_response(serializer.errors, status=400)

    instance = serializer.save()
    return _json_http_response(
        ProductSerializer(instance).data,
        status=201,
    )
