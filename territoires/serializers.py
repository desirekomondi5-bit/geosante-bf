from rest_framework_gis.serializers import GeoFeatureModelSerializer
from .models import Province, Region
from rest_framework import serializers


class ProvinceSerializer(GeoFeatureModelSerializer):

    class Meta:
        model = Province
        geo_field = 'geometrie'
        fields = [
            'id',
            'nom',
            'code',
            'region',
        ]
        
class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = ['id', 'nom', 'code']