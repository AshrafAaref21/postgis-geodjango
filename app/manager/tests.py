from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.gis.forms import OSMWidget
from django.test import RequestFactory, SimpleTestCase

from .models import Building, LandMark, LandParcel, Road


class SpatialAdminTests(SimpleTestCase):
    def test_geometry_fields_use_map_widgets(self):
        request = RequestFactory().get("/admin/")
        request.user = get_user_model()(is_staff=True, is_superuser=True)

        for model, field in (
            (LandParcel, "geom"),
            (LandMark, "location"),
            (Road, "geom"),
            (Building, "geom"),
        ):
            with self.subTest(model=model.__name__):
                form = admin.site.get_model_admin(model).get_form(request)
                self.assertIsInstance(form.base_fields[field].widget, OSMWidget)
