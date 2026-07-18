from rest_framework.routers import DefaultRouter
from .views import ProvinceViewSet, RegionViewSet

router = DefaultRouter()
router.register('provinces', ProvinceViewSet)
router.register('regions', RegionViewSet)

urlpatterns = router.urls