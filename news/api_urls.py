from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import ArticleViewSet, UserPreferenceViewSet

router = DefaultRouter()
router.register(r'articles', ArticleViewSet, basename='article')
router.register(r'preferences', UserPreferenceViewSet, basename='userpreference')


urlpatterns = [
    path('', include(router.urls)),
]
