from rest_framework.viewsets import ModelViewSet
from mipro.models import Actividad
from mipro.api.serializers import ActividadSerializer

class ActividadApiViewSet(ModelViewSet):
    serializer_class = ActividadSerializer
    queryset = Actividad.objects.all()