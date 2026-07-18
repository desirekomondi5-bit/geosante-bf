from django.db import models
from django.contrib.auth.models import User


class Profil(models.Model):

    class Role(models.TextChoices):
        CONTRIBUTEUR = 'CONTRIBUTEUR', 'Contributeur'
        VALIDATEUR = 'VALIDATEUR', 'Validateur'
        ADMINISTRATEUR = 'ADMINISTRATEUR', 'Administrateur'

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.CONTRIBUTEUR,
    )

    def __str__(self):
        return f"{self.user.username} ({self.role})"