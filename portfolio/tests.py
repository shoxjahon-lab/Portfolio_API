from django.core.management import call_command
from django.test import TestCase
from rest_framework.test import APIClient
from .models import Profile, Project


class PortfolioAPITests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_demo", verbosity=0)

    def setUp(self):
        self.client = APIClient()

    def test_profile(self):
        self.assertEqual(self.client.get("/api/profile/").status_code, 200)
        self.assertEqual(self.client.get("/api/profile/").json()["role"], "Full Stack Developer")

    def test_projects_and_details(self):
        self.assertEqual(len(self.client.get("/api/projects/").json()), 3)
        detail = self.client.get("/api/projects/hayotplus/")
        self.assertEqual(detail.status_code, 200)
        self.assertIn("DRF", detail.json()["technologies"])

    def test_search(self):
        self.assertEqual(len(self.client.get("/api/projects/?search=HayotPlus").json()), 1)

    def test_unpublished_projects_hidden(self):
        Project.objects.filter(slug="hayotplus").update(is_published=False)
        self.assertEqual(self.client.get("/api/projects/hayotplus/").status_code, 404)
        self.assertEqual(len(self.client.get("/api/projects/").json()), 2)

    def test_skills_services(self):
        self.assertEqual(len(self.client.get("/api/skills/").json()), 7)
        self.assertEqual(len(self.client.get("/api/services/").json()), 3)

    def test_read_only(self):
        self.assertEqual(self.client.post("/api/projects/", {"title": "new"}, format="json").status_code, 405)

    def test_seed_is_idempotent_and_preserves_edits(self):
        Profile.objects.filter(pk=1).update(role="Updated role")
        call_command("seed_demo", verbosity=0)
        self.assertEqual(Profile.objects.get(pk=1).role, "Updated role")
        self.assertEqual(Project.objects.count(), 3)

    def test_cors_local_only(self):
        res = self.client.get("/api/projects/", HTTP_ORIGIN="http://localhost:5173")
        self.assertEqual(res["Access-Control-Allow-Origin"], "http://localhost:5173")
        res = self.client.get("/api/projects/", HTTP_ORIGIN="https://untrusted.example")
        self.assertNotIn("Access-Control-Allow-Origin", res)

    def test_openapi_and_swagger(self):
        res = self.client.get("/api/schema/", HTTP_ACCEPT="application/vnd.oai.openapi+json")
        self.assertEqual(res.status_code, 200)
        self.assertIn("/api/projects/{slug}/", res.json()["paths"])
        self.assertEqual(self.client.get("/docs/").status_code, 200)
