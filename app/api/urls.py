from rest_framework import routers

from .views import (
    AdministrativeBoundaryViewSet,
    BuildingViewSet,
    LandMarkViewSet,
    LandParcelViewSet,
    OwnerViewSet,
    RoadViewSet,
)

router = routers.DefaultRouter()
router.register(r"owners", OwnerViewSet)
router.register(r"landparcels", LandParcelViewSet)
router.register(r"landmarks", LandMarkViewSet)
router.register(r"administrativeboundaries", AdministrativeBoundaryViewSet)
router.register(r"roads", RoadViewSet)
router.register(r"buildings", BuildingViewSet)

urlpatterns = router.urls
