from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Prefetch
from .models import Article, Category, UserPreference
from .serializers import ArticleSerializer, UserPreferenceSerializer
from .utils import text_to_speech
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
class ArticleViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Article.objects.select_related('category').all().order_by('-published_date')  # Add queryset here
    serializer_class = ArticleSerializer
    permission_classes = [permissions.AllowAny]

    @method_decorator(cache_page(60*2))  # cache for 2 minutes
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def generate_audio(self, request, pk=None):
        article = self.get_object()
        if not article.short_summary:
            return Response({'error': 'Short summary required'}, status=status.HTTP_400_BAD_REQUEST)
        audio_url = text_to_speech(article.short_summary, article.pk)
        article.audio_url = audio_url
        article.save()
        return Response({'audio_url': audio_url})


class UserPreferenceViewSet(viewsets.ModelViewSet):
    queryset = UserPreference.objects.all()  # Add queryset here
    serializer_class = UserPreferenceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Override to filter by current user
        return UserPreference.objects.filter(user=self.request.user).prefetch_related('preferred_categories')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
