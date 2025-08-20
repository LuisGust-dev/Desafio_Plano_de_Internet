from django.db import models

class Venda(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField()
    telefone = models.CharField(max_length=20)
    
    celulares = models.PositiveIntegerField(default=0)
    computadores = models.PositiveIntegerField(default=0)
    smart_tvs = models.PositiveIntegerField(default=0)
    tv_box = models.PositiveIntegerField(default=0)
    outros = models.PositiveIntegerField(default=0)
    
    cliente_gamer = models.BooleanField(default=False)
    
    peso_total = models.FloatField()
    plano = models.CharField(max_length=20)
    velocidade = models.CharField(max_length=20)
    
    data_venda = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nome} - {self.plano}"
