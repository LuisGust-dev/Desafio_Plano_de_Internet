from rest_framework import serializers

class CalculadoraSerializer(serializers.Serializer):
    celulares = serializers.IntegerField(min_value=0)
    computadores = serializers.IntegerField(min_value=0)
    smart_tvs = serializers.IntegerField(min_value=0)
    tv_box = serializers.IntegerField(min_value=0)
    outros = serializers.IntegerField(min_value=0)
    cliente_gamer = serializers.BooleanField(default=False)
