from django.urls import path
from rest_framework import routers
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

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

urlpatterns = [
    path("login/", TokenObtainPairView.as_view(), name="api_login"),
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
] + router.urls
