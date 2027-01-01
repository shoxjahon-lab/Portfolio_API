from django.core.management.base import BaseCommand
from django.db import transaction
from portfolio.models import Profile, Project, Skill, Service


class Command(BaseCommand):
    help = "Add sample portfolio content without overwriting existing records."

    @transaction.atomic
    def handle(self, *args, **options):
        Profile.objects.get_or_create(pk=1, defaults={
            "name": "Шохжахон",
            "role": "Full Stack Developer",
            "about": "Разрабатываю веб-сайты и приложения, от интерфейса до серверной логики.",
            "github_url": "https://github.com/shoxjahon-lab",
        })
        projects = [
            ("hayotplus", "HayotPlus", "Учебный прототип веб-приложения о качестве воздуха и записи на приём.", "React, Django, DRF", "https://github.com/shoxjahon-lab/HayotPlus"),
            ("pdp-junior", "PDP Junior", "Учебный портал с уроками, рейтингом и магазином баллов.", "HTML, CSS, JavaScript, DRF", ""),
            ("birzumda", "BirZumda", "Учебный интернет-каталог с карточками товаров и блогом.", "Python, Django, HTML, CSS", ""),
        ]
        for index, (slug, title, description, technologies, url) in enumerate(projects, 1):
            Project.objects.get_or_create(slug=slug, defaults={
                "title": title, "description": description, "technologies": technologies,
                "github_url": url, "position": index,
            })
        for index, (name, category) in enumerate([
            ("HTML", "Frontend"), ("CSS", "Frontend"), ("JavaScript", "Frontend"),
            ("Python", "Backend"), ("Django", "Backend"), ("Django REST Framework", "API"), ("SQL", "Database"),
        ], 1):
            Skill.objects.get_or_create(name=name, defaults={"category": category, "position": index})
        for index, (title, description) in enumerate([
            ("Сайты и интерфейсы", "Адаптивные страницы и интерактивные веб-интерфейсы."),
            ("Backend и API", "Веб-приложения и серверная логика на Python и Django REST Framework."),
            ("Доработки", "Исправления интерфейса и улучшения небольших веб-проектов."),
        ], 1):
            Service.objects.get_or_create(title=title, defaults={"description": description, "position": index})
        self.stdout.write(self.style.SUCCESS("Demo content is ready."))
