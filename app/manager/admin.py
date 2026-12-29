from django.contrib import admin
from leaflet.admin import LeafletGeoAdmin

from .models import AdministrativeBoundary, Building, LandMark, LandParcel, Owner, Road


@admin.register(Owner)
class OwnerAdmin(LeafletGeoAdmin):
    list_display = ("full_name", "email", "phone_number", "gender")
    search_fields = ("full_name", "email", "phone_number")
    list_filter = ("created_at", "updated_at")
    ordering = ("created_at",)


@admin.register(LandParcel)
class LandParcelAdmin(LeafletGeoAdmin):
    list_display = ("parcel_number", "land_use_type", "area", "owner")
    search_fields = ("parcel_number",)
    list_filter = ("land_use_type", "created_at", "updated_at")
    ordering = ("created_at",)


@admin.register(LandMark)
class LandMarkAdmin(LeafletGeoAdmin):
    list_display = ("name", "landmark_type", "location")
    search_fields = ("name",)
    list_filter = ("landmark_type", "created_at", "updated_at")
    ordering = ("created_at",)


@admin.register(Road)
class RoadAdmin(LeafletGeoAdmin):
    list_display = ("name", "road_type", "geom")
    search_fields = ("name",)
    list_filter = ("road_type", "created_at", "updated_at")
    ordering = ("created_at",)


@admin.register(Building)
class BuildingAdmin(LeafletGeoAdmin):
    list_display = ("name", "building_type", "parcel", "owner")
    search_fields = ("name",)
    list_filter = ("building_type", "created_at", "updated_at")
    ordering = ("created_at",)


@admin.register(AdministrativeBoundary)
class AdministrativeBoundaryAdmin(LeafletGeoAdmin):
    list_display = ("name", "boundary_type", "geom")
    search_fields = ("name",)
    list_filter = ("boundary_type", "created_at", "updated_at")
    ordering = ("created_at",)
