from django.utils import timezone
from datetime import date
from django.db import models
from django.conf import settings
from django.utils.text import slugify
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils.crypto import get_random_string


class GroupTask(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Todo(models.Model):
    status = (
        ("Pending", "PENDING"),
        ("In Progess", "IN PROGRESS"),
        ("Completed", "COMPLETED"),
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    group = models.ForeignKey(GroupTask, on_delete=models.CASCADE, related_name="todos")
    title = models.CharField(max_length=200)
    slug = models.SlugField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, default="Pending", choices=status)
    start_date = models.DateField(default=timezone.now().date())
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


@receiver(post_save, sender=Todo)
def add_slug_on_save(sender, instance, *args, **kwargs):
    if not instance.slug:
        instance.slug = slugify(instance.title)
        if Todo.objects.filter(slug=instance.slug).exists():
            slug = f"{instance.slug}-{get_random_string(5)}"
            instance.slug = slug

        instance.save()
