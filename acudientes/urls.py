from rest_framework.routers import DefaultRouter
from .views import AcudienteViewSet

router = DefaultRouter()
router.register(r'acudientes', AcudienteViewSet, basename='acudientes')

urlpatterns = router.urls