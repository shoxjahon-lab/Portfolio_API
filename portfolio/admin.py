from django.contrib import admin
from .models import Profile, Project, Service, Skill


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("name", "role")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "position", "is_published")
    list_filter = ("is_published",)
    search_fields = ("title", "description", "technologies")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "position")
    list_filter = ("category",)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "position")
