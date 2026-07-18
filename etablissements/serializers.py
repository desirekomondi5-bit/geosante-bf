from rest_framework_gis.serializers import GeoFeatureModelSerializer
from .models import Etablissement


class EtablissementSerializer(GeoFeatureModelSerializer):

    class Meta:
        model = Etablissement
        geo_field = 'localisation'
        fields = [
            'id',
            'nom',
            'type_etablissement',
            'statut',
            'source',
            'niveau_confiance',
            'province',
        ]