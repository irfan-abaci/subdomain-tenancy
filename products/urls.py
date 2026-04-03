from django.urls import path

from .views import product_list_create

urlpatterns = [
    path("", product_list_create, name="product-list-create"),
]
