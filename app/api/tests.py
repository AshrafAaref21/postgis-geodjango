from django.contrib.gis.geos import Point
from django.urls import reverse
from manager.models import LandMark, Owner
from rest_framework.test import APITestCase


class APIListTests(APITestCase):
    def test_owners_are_filtered_before_pagination(self):
        Owner.objects.create(full_name="Other Owner", email="other@example.com")
        owners = Owner.objects.bulk_create(
            [
                Owner(full_name="Test Owner", email=f"owner{i}@example.com")
                for i in range(11)
            ]
        )
        url = reverse("owner-list")

        first_page = self.client.get(url, {"full_name": "Test Owner"}).json()

        self.assertEqual(first_page["count"], 11)
        self.assertEqual(
            [owner["id"] for owner in first_page["results"]],
            [owner.pk for owner in owners[:10]],
        )
        self.assertIsNone(first_page["previous"])

        second_page = self.client.get(first_page["next"]).json()

        self.assertEqual(
            [owner["id"] for owner in second_page["results"]], [owners[10].pk]
        )
        self.assertIsNone(second_page["next"])

    def test_landmark_filter_preserves_geojson_results(self):
        landmark = LandMark.objects.create(
            name="Park", landmark_type="park", location=Point(1, 2)
        )
        LandMark.objects.create(
            name="School", landmark_type="school", location=Point(3, 4)
        )

        response = self.client.get(reverse("landmark-list"), {"landmark_type": "park"})

        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["count"], 1)
        self.assertEqual(data["results"]["type"], "FeatureCollection")
        self.assertEqual(
            [feature["id"] for feature in data["results"]["features"]], [landmark.pk]
        )

    def test_browsable_api_renders_filter_form(self):
        response = self.client.get(reverse("owner-list"), HTTP_ACCEPT="text/html")

        self.assertContains(response, 'name="full_name"')
