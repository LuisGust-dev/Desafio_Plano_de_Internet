from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import VendaSerializer
from django.core.mail import send_mail
from django.conf import settings

class ContratarPlanoAPIView(APIView):
    def post(self, request):
        serializer = VendaSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        venda = serializer.save()

        # Preparar e-mail
        assunto = f"Confirmação de Contratação de Plano - {venda.plano}"
        mensagem = f"""
Olá {venda.nome},

Obrigado por contratar o plano {venda.plano} ({venda.velocidade}).

Detalhes da contratação:
- Celulares: {venda.celulares}
- Computadores: {venda.computadores}
- Smart TVs: {venda.smart_tvs}
- TV Box: {venda.tv_box}
- Outros: {venda.outros}
- Cliente Gamer: {"Sim" if venda.cliente_gamer else "Não"}
- Peso Total: {venda.peso_total}

Atenciosamente,
Operadora
"""
        # Enviar e-mail para cliente
        send_mail(
            subject=assunto,
            message=mensagem,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[venda.email],
        )
        # Enviar e-mail para vendedor
        send_mail(
            subject=f"Nova venda realizada: {venda.plano}",
            message=mensagem,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=["operacoes@micks.com.br"],
        )

        return Response(serializer.data, status=status.HTTP_201_CREATED)
