from manager.models import (
    AdministrativeBoundary,
    Building,
    LandMark,
    LandParcel,
    Owner,
    Road,
)
from rest_framework import viewsets

from .serializers import (
    AdministrativeBoundarySerializer,
    BuildingSerializer,
    LandMarkSerializer,
    LandParcelSerializer,
    OwnerSerializer,
    RoadSerializer,
)


class OwnerViewSet(viewsets.ModelViewSet):
    queryset = Owner.objects.order_by("pk")
    serializer_class = OwnerSerializer
    filterset_fields = ("full_name",)


class LandParcelViewSet(viewsets.ModelViewSet):
    queryset = LandParcel.objects.order_by("pk")
    serializer_class = LandParcelSerializer
    filterset_fields = ("parcel_number", "land_use_type", "owner")


class LandMarkViewSet(viewsets.ModelViewSet):
    queryset = LandMark.objects.order_by("pk")
    serializer_class = LandMarkSerializer
    filterset_fields = ("landmark_type",)


class AdministrativeBoundaryViewSet(viewsets.ModelViewSet):
    queryset = AdministrativeBoundary.objects.order_by("pk")
    serializer_class = AdministrativeBoundarySerializer
    filterset_fields = ("boundary_type",)


class RoadViewSet(viewsets.ModelViewSet):
    queryset = Road.objects.order_by("pk")
    serializer_class = RoadSerializer
    filterset_fields = ("road_type",)


class BuildingViewSet(viewsets.ModelViewSet):
    queryset = Building.objects.order_by("pk")
    serializer_class = BuildingSerializer
    filterset_fields = ("building_type", "parcel", "owner")
