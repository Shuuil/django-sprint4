from django.urls import path

from blog.views import profile_view
from . import views

app_name = 'users'

urlpatterns = [
    path('auth/registration/', views.RegistrationView.as_view(), name='registration'),
    path('profile/<str:username>/', profile_view, name='profile'),
    path('profile/<str:username>/edit/', views.edit_profile, name='edit_profile'),
]
