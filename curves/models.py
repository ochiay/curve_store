from django.db import models
from django.conf import settings

class Data(models.Model):

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete = models.CASCADE,
        related_name="curves"
    )

    name = models.CharField(max_length = 30)

    file = models.FileField(
        upload_to = "curves/svg",
        help_text = "Загрузи SVG-файл"
    )

    preview = models.ImageField(
        upload_to = "curves/preview",
        blank = True,
        null = True,
        help_text = "PNG превью для отображения"
    )

    desc = models.TextField(
        blank = True,

    )

    #tag

    version = models.CharField(max_length = 6)
    def __str__(self):
        return f'{self.name}'
