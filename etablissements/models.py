from django.contrib.gis.db import models
from core.models import BaseModel
from territoires.models import Province


class Etablissement(BaseModel):

    class TypeEtablissement(models.TextChoices):
        CSPS = 'CSPS', 'CSPS'
        CMA = 'CMA', 'CMA'
        CHR = 'CHR', 'CHR'
        CHU = 'CHU', 'CHU'
        CLINIQUE = 'CLINIQUE', 'Clinique privée'
        CABINET = 'CABINET', 'Cabinet médical'
        AUTRE = 'AUTRE', 'Autre'

    class Statut(models.TextChoices):
        BROUILLON = 'BROUILLON', 'Brouillon'
        EN_VALIDATION = 'EN_VALIDATION', 'En validation'
        PUBLIE = 'PUBLIE', 'Publié'

    nom = models.CharField(max_length=255)
    type_etablissement = models.CharField(
        max_length=20,
        choices=TypeEtablissement.choices,
        default=TypeEtablissement.AUTRE,
    )
    statut = models.CharField(
        max_length=20,
        choices=Statut.choices,
        default=Statut.BROUILLON,
    )
    source = models.CharField(max_length=255, blank=True)
    niveau_confiance = models.PositiveSmallIntegerField(default=50)
    province = models.ForeignKey(Province, on_delete=models.SET_NULL, null=True, blank=True, related_name='etablissements')    
    localisation = models.PointField(srid=4326, geography=True)

    def __str__(self):
        return self.nom
    
    def save(self, *args, **kwargs):
        if self.localisation:
            province_trouvee = Province.objects.filter(
                geometrie__contains=self.localisation
            ).first()
            self.province = province_trouvee
        super().save(*args, **kwargs)