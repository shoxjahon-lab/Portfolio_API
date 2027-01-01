from django.shortcuts import get_object_or_404
from rest_framework import filters, generics, viewsets
from drf_spectacular.utils import extend_schema
from .models import Profile, Project, Skill, Service
from .serializers import ProfileSerializer, ProjectSerializer, SkillSerializer, ServiceSerializer


class ProfileView(generics.RetrieveAPIView):
    serializer_class = ProfileSerializer

    @extend_schema(tags=["Profile"], summary="Get the portfolio profile")
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    def get_object(self):
        return get_object_or_404(Profile, pk=1)


class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Project.objects.filter(is_published=True)
    serializer_class = ProjectSerializer
    lookup_field = "slug"
    filter_backends = [filters.SearchFilter]
    search_fields = ["title", "description", "technologies"]


class SkillViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer


class ServiceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
