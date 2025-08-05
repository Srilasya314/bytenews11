# users/models.py
from django.contrib.auth.models import User
from django.db import models
from news.models import Article
from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    preferences = models.ManyToManyField('news.Category', blank=True)
    viewed_articles = models.ManyToManyField('news.Article', blank=True)

    def __str__(self):
        return self.user.username

