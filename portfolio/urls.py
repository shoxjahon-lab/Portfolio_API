from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProfileView, ProjectViewSet, SkillViewSet, ServiceViewSet

router = DefaultRouter()
router.register("projects", ProjectViewSet, basename="project")
router.register("skills", SkillViewSet, basename="skill")
router.register("services", ServiceViewSet, basename="service")

urlpatterns = [
    path("profile/", ProfileView.as_view(), name="profile"),
    path("", include(router.urls)),
]
