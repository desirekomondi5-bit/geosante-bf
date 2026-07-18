import json
from django.core.management.base import BaseCommand
from territoires.models import Region, Province
from django.contrib.gis.geos import GEOSGeometry, MultiPolygon


class Command(BaseCommand):
    help = "Importe les régions depuis le fichier GeoJSON HDX"

    def handle(self, *args, **options):
        self.importer_regions()
        self.importer_provinces()

    def importer_regions(self):
        chemin_fichier = "data/bfa_admin1.geojson"
        with open(chemin_fichier, encoding='utf-8') as f:
            data = json.load(f)

        compteur_crees = 0

        for feature in data['features']:
            proprietes = feature['properties']

            nom = proprietes.get('adm1_name1') or proprietes.get('adm1_name')
            code = proprietes.get('adm1_pcode')

            region, created = Region.objects.get_or_create(
                code=code,
                defaults={'nom': nom},
            )

            if created:
                compteur_crees += 1

        self.stdout.write(
            self.style.SUCCESS(f"{compteur_crees} régions créées.")
        )

    def importer_provinces(self):
        chemin_fichier = "data/bfa_admin2.geojson"

        with open(chemin_fichier, encoding='utf-8') as f:
            data = json.load(f)

        compteur_crees = 0

        for feature in data['features']:
            proprietes = feature['properties']
            geometrie = feature['geometry']

            nom = proprietes.get('adm2_name1') or proprietes.get('adm2_name')
            code = proprietes.get('adm2_pcode')
            code_region = proprietes.get('adm1_pcode')

            region = Region.objects.filter(code=code_region).first()
            
            geom_obj = GEOSGeometry(json.dumps(geometrie))
            if geom_obj.geom_type == 'Polygon':
                    geom_obj = MultiPolygon(geom_obj)
                    
            province, created = Province.objects.get_or_create(
                code=code,
                defaults={
                    'nom': nom,
                    'region': region,
                    'geometrie': geom_obj,
                },
            )

            if created:
                compteur_crees += 1

        self.stdout.write(
            self.style.SUCCESS(f"{compteur_crees} provinces créées.")
        )