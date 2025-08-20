from django.urls import path
from .views import ContratarPlanoAPIView

urlpatterns = [
    path("contratar/", ContratarPlanoAPIView.as_view(), name="contratar-plano"),
]
