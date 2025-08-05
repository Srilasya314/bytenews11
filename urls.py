from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from django.conf import settings
from django.conf.urls.static import static




urlpatterns = [
    path('admin/', admin.site.urls),  
    path('users/', include('users.urls')),
    path('', include('news.urls')),
    # path('', include('news.urls', namespace='news')), 
    path('', include('django.contrib.auth.urls')),
    path('', include('users.urls')),  # This handles home
    path('articles/', include(('news.urls', 'news'), namespace='news')),
    path('', include('news.urls', namespace='news')),
    path('api/', include('news.api_urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


