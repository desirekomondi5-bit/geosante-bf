from rest_framework import serializers
from .models import Contribution

class ContributionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contribution
        fields = [
            'id',
            'type_action',
            'etablissement',
            'donnees_proposees',
            'statut',
            'auteur',
            'validateur',
            'commentaire_validation',
            'created_at',
        ]
        read_only_fields = ['statut', 'validateur', 'created_at']