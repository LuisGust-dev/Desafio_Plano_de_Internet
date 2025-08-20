from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import CalculadoraSerializer

class CalcularPlanoAPIView(APIView):
    def post(self, request):
        serializer = CalculadoraSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        # Pesos individuais
        pesos = {
            "celulares": 0.8,
            "computadores": 0.5,
            "smart_tvs": 0.4,
            "tv_box": 0.6,
            "outros": 0.1
        }

        # Cálculo do peso total
        peso_total = (
            data["celulares"] * pesos["celulares"] +
            data["computadores"] * pesos["computadores"] +
            data["smart_tvs"] * pesos["smart_tvs"] +
            data["tv_box"] * pesos["tv_box"] +
            data["outros"] * pesos["outros"]
        )

        # Multiplicador Gamer
        if data["cliente_gamer"]:
            peso_total *= 2

        # Definir plano
        if peso_total < 1.0:
            plano = "Prata"
            velocidade = "100 Mb"
        elif 1.0 <= peso_total <= 2.0:
            plano = "Bronze"
            velocidade = "300 Mb"
        elif 2.0 < peso_total < 3.0:
            plano = "Ouro"
            velocidade = "500 Mb"
        else:  # >= 3.0
            plano = "Diamante"
            velocidade = "800 Mb"

        return Response({
            "peso_total": round(peso_total, 2),
            "plano": plano,
            "velocidade": velocidade
        })
