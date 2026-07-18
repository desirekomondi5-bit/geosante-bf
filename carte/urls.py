from django.urls import path
from .views import afficher_carte

urlpatterns = [
    path('', afficher_carte, name='carte'),
]