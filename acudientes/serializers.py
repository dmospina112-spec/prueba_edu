from rest_framework import serializers
from .models import Acudiente


class AcudienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Acudiente
        fields = '__all__'
        read_only_fields = ['id', 'fecha_registro', 'fecha_ultima_modificacion']
