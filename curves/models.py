from django.db import models
from django.conf import settings


class PublishedManager(models.Manager):
    def get_queryset(self):
        return super.get_queryset().filter(status=Source.Status.PUBLISHED)


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Source(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'
        
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to="files/svg")
    preview = models.ImageField(upload_to="files/previews/", blank=True, null=True)
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="owned_curves")
    author = models.CharField(max_length=255, blank=True)
    tags = models.ManyToManyField(Tag, blank=True, related_name="curves")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=2,
        choices=Status,
        default=Status.DRAFT
    )
    
    objects = models.Manager()
    published = PublishedManager()

    class Meta:
        ordering = ['-title']
        
    def __str__(self):
        return self.title