from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.db import models
from django.utils import timezone



class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"

class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    summary = models.TextField(blank=True, null=True)
    short_summary = models.TextField(blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='articles')
    source_url = models.URLField(blank=True)
    source_name = models.CharField(max_length=100, default="BBC")
    audio_url = models.CharField(max_length=255, blank=True, null=True)
    published_date = models.DateTimeField(default=timezone.now, db_index=True)
    created_at = models.DateTimeField(default=timezone.now)
    class Meta:
        indexes = [
            models.Index(fields=['published_date']),
        ]

    def __str__(self):
        return self.title

class UserPreference(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    preferred_categories = models.ManyToManyField(Category, blank=True)  # <-- This is the correct field name
    def __str__(self):
        return f"{self.user.username}'s preferences"

class ReadingHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    read_at = models.DateTimeField(auto_now_add=True)

class SummaryFeedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    is_helpful = models.BooleanField()
    feedback_date = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ('user', 'article')

class ArticleRating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField()
    rated_at = models.DateTimeField(auto_now=True)
