# news/serializers.py
from rest_framework import serializers
from .models import Article, Category, UserPreference

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']

class ArticleSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Article
        fields = ['id', 'title', 'content', 'summary', 'short_summary', 'category', 'source_url', 'source_name', 'audio_url', 'published_date']

class UserPreferenceSerializer(serializers.ModelSerializer):
    preferred_categories = CategorySerializer(many=True)

    class Meta:
        model = UserPreference
        fields = ['user', 'preferred_categories']
