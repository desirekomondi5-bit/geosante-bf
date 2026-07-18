from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('etablissements', '0004_creer_vue_martin'),
    ]

    operations = [
        migrations.RunSQL(
            sql="""
                DROP VIEW IF EXISTS etablissements_publies;
                CREATE VIEW etablissements_publies AS
                SELECT
                    id,
                    nom,
                    type_etablissement,
                    statut,
                    source,
                    niveau_confiance,
                    province_id,
                    created_at,
                    updated_at,
                    ST_SetSRID(localisation::geometry, 4326) AS geom
                FROM etablissements_etablissement
                WHERE statut = 'PUBLIE';
                SELECT populate_geometry_columns('public.etablissements_publies'::regclass);
            """,
            reverse_sql="""
                DROP VIEW IF EXISTS etablissements_publies;
            """
        ),
    ]
