from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('etablissements', '0003_etablissement_province'),
    ]

    operations = [
        migrations.RunSQL(
            sql="""
                CREATE VIEW etablissements_publies AS
                SELECT * FROM etablissements_etablissement
                WHERE statut = 'PUBLIE';
            """,
            reverse_sql="DROP VIEW etablissements_publies;"
        ),
    ]