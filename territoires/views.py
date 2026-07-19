from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.core.cache import cache
from .models import Province, Region
from .serializers import ProvinceSerializer, RegionSerializer


class ProvinceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Province.objects.all()
    serializer_class = ProvinceSerializer

    @action(detail=False, methods=['get'])
    def statistiques(self, request):
        resultat_cache = cache.get('statistiques_provinces')
        if resultat_cache:
            return Response(resultat_cache)

        provinces = Province.objects.all()
        valeurs = sorted([p.nombre_etablissements() for p in provinces])
        n = len(valeurs)

        def quantile(p):
            index = int(p * (n - 1))
            return valeurs[index]

        seuil_25 = quantile(0.25)
        seuil_50 = quantile(0.50)
        seuil_75 = quantile(0.75)

        def classer(valeur):
            if valeur <= seuil_25:
                return 1
            elif valeur <= seuil_50:
                return 2
            elif valeur <= seuil_75:
                return 3
            else:
                return 4

        donnees = [
            {
                'id': province.id,
                'province': province.nom,
                'code': province.code,
                'nombre_etablissements': province.nombre_etablissements(),
                'classe_densite': classer(province.nombre_etablissements()),
            }
            for province in provinces
        ]

        resultat = {
            'seuils': {'q25': seuil_25, 'q50': seuil_50, 'q75': seuil_75},
            'provinces': donnees,
        }

        cache.set('statistiques_provinces', resultat, timeout=300)
        return Response(resultat)


class RegionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Region.objects.all()
    serializer_class = RegionSerializer