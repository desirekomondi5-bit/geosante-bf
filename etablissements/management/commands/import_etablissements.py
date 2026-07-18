import json
from django.core.management.base import BaseCommand
from django.contrib.gis.geos import GEOSGeometry
from etablissements.models import Etablissement


MAPPING_TYPE = {
    'csps': Etablissement.TypeEtablissement.CSPS,
    'dispensaire': Etablissement.TypeEtablissement.CSPS,
    'maternite': Etablissement.TypeEtablissement.CSPS,
    'centre medical': Etablissement.TypeEtablissement.CMA,
    'hospital': Etablissement.TypeEtablissement.CHR,
    'clinic': Etablissement.TypeEtablissement.CLINIQUE,
    'doctors': Etablissement.TypeEtablissement.CABINET,
}

class Command(BaseCommand):
    help = "Importe les établissements de santé depuis le fichier GeoJSON HOTOSM"

    def handle(self, *args, **options):
        chemin_fichier = "data/health_facilities.geojson"

        with open(chemin_fichier, encoding='utf-8') as f:
            data = json.load(f)

        compteur_crees = 0
        compteur_ignores = 0

        for feature in data['features']:
            proprietes = feature['properties']
            geometrie_brute = feature['geometry']

            geom = GEOSGeometry(json.dumps(geometrie_brute))

            if geom.geom_type in ('Polygon', 'MultiPolygon'):
                geom = geom.centroid

            if geom.geom_type != 'Point':
                compteur_ignores += 1
                continue

            nom = proprietes.get('name') or proprietes.get('name_latin') or 'Établissement sans nom'

            type_source = (proprietes.get('name_latin') or proprietes.get('amenity') or '').lower()
            type_etablissement = MAPPING_TYPE.get(
                type_source,
                Etablissement.TypeEtablissement.AUTRE,
            )

            osm_id = proprietes.get('id', '')
            source = f"OSM:{osm_id}"

            champs_a_verifier = ['name', 'amenity', 'addr_city', 'healthcare']
            champs_remplis = sum(1 for c in champs_a_verifier if proprietes.get(c))
            niveau_confiance = int((champs_remplis / len(champs_a_verifier)) * 100)

            _, created = Etablissement.objects.get_or_create(
                source=source,
                defaults={
                    'nom': nom,
                    'type_etablissement': type_etablissement,
                    'localisation': geom,
                    'niveau_confiance': niveau_confiance,
                    'statut': Etablissement.Statut.PUBLIE,
                },
            )

            if created:
                compteur_crees += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"{compteur_crees} établissements créés, {compteur_ignores} ignorés (géométrie invalide)."
            )
        )