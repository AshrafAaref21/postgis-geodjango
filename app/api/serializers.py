from manager.models import (
    AdministrativeBoundary,
    Building,
    LandMark,
    LandParcel,
    Owner,
    Road,
)
from rest_framework import serializers
from rest_framework_gis.serializers import GeoFeatureModelSerializer


class OwnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Owner
        fields = "__all__"


class LandParcelSerializer(GeoFeatureModelSerializer):
    class Meta:
        model = LandParcel
        geo_field = "geom"
        fields = "__all__"


class LandMarkSerializer(GeoFeatureModelSerializer):
    class Meta:
        model = LandMark
        geo_field = "location"
        fields = "__all__"


class AdministrativeBoundarySerializer(GeoFeatureModelSerializer):
    class Meta:
        model = AdministrativeBoundary
        geo_field = "geom"
        fields = "__all__"


class RoadSerializer(GeoFeatureModelSerializer):
    class Meta:
        model = Road
        geo_field = "geom"
        fields = "__all__"


class BuildingSerializer(GeoFeatureModelSerializer):
    # parcel = serializers.StringRelatedField()

    class Meta:
        model = Building
        geo_field = "geom"
        fields = "__all__"
