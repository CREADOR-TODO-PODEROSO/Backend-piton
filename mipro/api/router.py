from rest_framework.routers import DefaultRouter
from mipro.api.views import ActividadApiViewSet

router_actividades = DefaultRouter()
router_actividades.register(r'actividades', ActividadApiViewSet, basename='actividades')