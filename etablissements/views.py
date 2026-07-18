from rest_framework import viewsets
from django.contrib.gis.geos import Point
from django.contrib.gis.measure import D
from .models import Etablissement
from .serializers import EtablissementSerializer


class EtablissementViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = EtablissementSerializer

    def get_queryset(self):
        queryset = Etablissement.objects.filter(
            statut=Etablissement.Statut.PUBLIE
        )

        lat = self.request.query_params.get('lat')
        lon = self.request.query_params.get('lon')
        rayon = self.request.query_params.get('rayon', 5000)

        if lat and lon:
            point_utilisateur = Point(float(lon), float(lat), srid=4326)
            queryset = queryset.filter(
                localisation__distance_lte=(point_utilisateur, D(m=float(rayon)))
            ).order_by('localisation')

        return queryset