
from django.db import models


class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=120)
    year = models.IntegerField()

    cover_url = models.URLField(
        "Ссылка на обложку",
        blank=True
    )

    file = models.FileField(
        "Файл книги",
        upload_to="books/",
        blank=True,
        null=True
    )

    download_url = models.URLField(
        "Ссылка для скачивания",
        blank=True
    )

    is_full_version = models.BooleanField(
        "Полная версия для скачивания",
        default=False
    )

    is_available = models.BooleanField(default=True)

    genres = models.ManyToManyField(
        Genre,
        related_name="books",
        blank=True
    )

    def __str__(self):
        return f"{self.title} — {self.author}"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "is_available": self.is_available,
            "is_full_version": self.is_full_version,
            "genres": list(self.genres.values_list("name", flat=True))
        }
