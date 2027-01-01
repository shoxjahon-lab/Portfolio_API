from rest_framework import serializers
from .models import Profile, Project, Service, Skill


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ("name", "role", "about", "github_url")


class ProjectSerializer(serializers.ModelSerializer):
    technologies = serializers.SerializerMethodField()

    def get_technologies(self, obj) -> list[str]:
        return [item.strip() for item in obj.technologies.split(",") if item.strip()]

    class Meta:
        model = Project
        fields = ("id", "title", "slug", "description", "technologies", "github_url")


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ("id", "name", "category")


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ("id", "title", "description")
