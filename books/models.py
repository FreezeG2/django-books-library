
from django.db import models


class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=120)
    year = models.IntegerField()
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
            "genres": list(self.genres.values_list("name", flat=True))
        }
