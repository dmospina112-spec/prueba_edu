from rest_framework import viewsets
from .models import Acudiente
from .serializers import AcudienteSerializer


class AcudienteViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar CRUD de Acudientes.
    """
    queryset = Acudiente.objects.all().order_by('apellidos', 'nombres')
    serializer_class = AcudienteSerializer