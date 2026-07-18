from rest_framework.routers import DefaultRouter
from .views import EtablissementViewSet

router = DefaultRouter()
router.register('etablissements', EtablissementViewSet, basename='etablissement')
urlpatterns = router.urls
