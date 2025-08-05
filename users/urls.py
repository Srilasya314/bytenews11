from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from .views import register
from .views import register,  home
from .views import home, history_view 

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', home, name='home'),  # This becomes your homepage
    path('register/', register, name='register'),
    path('history/', history_view, name='history'),
]
