from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import inscription

urlpatterns = [
    path('inscription/', inscription, name='inscription'),
    path('login/', LoginView.as_view(template_name='comptes/login.html'), name='login'),
    path('logout/', LogoutView.as_view(next_page='carte'), name='logout'),
]