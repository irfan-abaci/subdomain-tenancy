from django.urls import path

from .views import ClientCreateAPIView

urlpatterns = [
    path("clients/", ClientCreateAPIView.as_view(), name="client-create"),
]
