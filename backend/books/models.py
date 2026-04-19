from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255, null=True, blank=True)
    description = models.TextField()
    rating = models.FloatField(null=True, blank=True)
    reviews = models.TextField(null=True, blank=True)
    book_url = models.URLField()

    def __str__(self):
        return self.title