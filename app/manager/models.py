from django.contrib.gis.db import models as gis_models
from django.db import models

land_use_choices = [
    ("residential", "Residential"),
    ("commercial", "Commercial"),
    ("industrial", "Industrial"),
    ("agricultural", "Agricultural"),
    ("recreational", "Recreational"),
]

owner_gender = [
    ("male", "Male"),
    ("female", "Female"),
    ("other", "Other"),
]

landmark_type_choices = [
    ("school", "School"),
    ("hospital", "Hospital"),
    ("park", "Park"),
    ("market", "Market"),
    ("religious", "Religious"),
    ("monument", "Monument"),
    ("other", "Other"),
]


class Owner(models.Model):
    full_name = models.CharField(max_length=255)
    id_number = models.CharField(max_length=50, blank=True, null=True)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    gender = models.CharField(
        max_length=10, blank=True, null=True, choices=owner_gender
    )

    user = models.OneToOneField(
        "auth.User",
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name="owner_profile",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name


class LandParcel(models.Model):
    parcel_number = models.CharField(max_length=255, unique=True)
    geom = gis_models.PolygonField(srid=4326)
    area = models.FloatField(null=True, blank=True)
    land_use_type = models.CharField(
        max_length=255, choices=land_use_choices, default="residential"
    )

    owner = models.ForeignKey(
        Owner, on_delete=models.CASCADE, related_name="land_parcels"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Parcel {self.parcel_number} - {self.land_use_type} ({self.area}) m²"


class LandMark(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    location = gis_models.PointField(srid=4326)

    landmark_type = models.CharField(
        max_length=255, choices=landmark_type_choices, default="other"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Road(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    geom = gis_models.LineStringField(srid=4326)
    road_type = models.CharField(
        max_length=255,
        choices=[
            ("asphalt", "Asphalt"),
            ("gravel", "Gravel"),
            ("dirt", "Dirt"),
            ("paved", "Paved"),
        ],
        default="paved",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Building(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    geom = gis_models.PolygonField(srid=4326)
    building_type = models.CharField(
        max_length=255,
        choices=[
            ("residential", "Residential"),
            ("commercial", "Commercial"),
            ("industrial", "Industrial"),
            ("institutional", "Institutional"),
        ],
        default="residential",
    )
    parcel = models.ForeignKey(
        LandParcel, on_delete=models.CASCADE, related_name="buildings"
    )
    owner = models.ForeignKey(
        Owner, on_delete=models.CASCADE, related_name="buildings_ownership"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class AdministrativeBoundary(models.Model):
    name = models.CharField(max_length=255)
    boundary_type = models.CharField(
        max_length=255,
        choices=[
            ("country", "Country"),
            ("district", "District"),
        ],
        default="country",
    )
    geom = gis_models.MultiPolygonField(srid=4326)
    shape_leng = models.FloatField(default=0.0)
    shape_area = models.FloatField(default=0.0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Administrative Boundary"
        verbose_name_plural = "Administrative Boundaries"

    def __str__(self):
        return self.name
