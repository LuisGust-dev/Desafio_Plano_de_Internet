from django.urls import path
from .views import CalcularPlanoAPIView

urlpatterns = [
    path("calcular/", CalcularPlanoAPIView.as_view(), name="calcular-plano"),
]
