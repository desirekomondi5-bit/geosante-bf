from django.db import models
from django.contrib.auth.models import User
from core.models import BaseModel
from etablissements.models import Etablissement


class Contribution(BaseModel):

    class TypeAction(models.TextChoices):
        CREATION = 'CREATION', 'Création'
        MODIFICATION = 'MODIFICATION', 'Modification'

    class Statut(models.TextChoices):
        EN_ATTENTE = 'EN_ATTENTE', 'En attente'
        VALIDEE = 'VALIDEE', 'Validée'
        REJETEE = 'REJETEE', 'Rejetée'

    type_action = models.CharField(
        max_length=20,
        choices=TypeAction.choices,
    )
    etablissement = models.ForeignKey(
        Etablissement,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='contributions',
    )
    donnees_proposees = models.JSONField()
    statut = models.CharField(
        max_length=20,
        choices=Statut.choices,
        default=Statut.EN_ATTENTE,
    )
    auteur = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='contributions_proposees',
    )
    validateur = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='contributions_validees',
    )
    commentaire_validation = models.TextField(blank=True)

    def __str__(self):
        return f"{self.type_action} - {self.statut}"

    CHAMPS_AUTORISES = {'nom', 'type_etablissement', 'localisation'}

    def valider(self, validateur):
        donnees_filtrees = {
            cle: valeur for cle, valeur in self.donnees_proposees.items()
            if cle in self.CHAMPS_AUTORISES
        }

        if self.type_action == self.TypeAction.CREATION:
            nouvel_etablissement = Etablissement.objects.create(**donnees_filtrees)
            self.etablissement = nouvel_etablissement
        elif self.type_action == self.TypeAction.MODIFICATION:
            for champ, valeur in donnees_filtrees.items():
                setattr(self.etablissement, champ, valeur)
            self.etablissement.save()

        self.statut = self.Statut.VALIDEE
        self.validateur = validateur
        self.save()

    def rejeter(self, validateur, commentaire=''):
        self.statut = self.Statut.REJETEE
        self.validateur = validateur
        self.commentaire_validation = commentaire
        self.save()