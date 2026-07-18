from django.urls import path
from .views import liste_contributions

urlpatterns = [
    path('', liste_contributions, name='validation'),
]