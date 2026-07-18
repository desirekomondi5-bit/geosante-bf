from django.contrib.gis.db import models
from core.models import BaseModel


class Region(BaseModel):
    nom = models.CharField(max_length=255, unique=True)
    code = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.nom


class Province(BaseModel):
    nom = models.CharField(max_length=255, unique=True)
    code = models.CharField(max_length=20, unique=True)
    geometrie = models.MultiPolygonField(srid=4326)
    region = models.ForeignKey(
        Region,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='provinces',
    )

    def __str__(self):
        return self.nom
    
    def nombre_etablissements(self):
        return self.etablissements.filter(
            statut='PUBLIE'
        ).count()