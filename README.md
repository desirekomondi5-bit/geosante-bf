# GéoSanté BF

Plateforme SIG de gestion et cartographie des établissements de santé du Burkina Faso.

## Stack technique

- Backend : Django + GeoDjango + Django REST Framework
- Base de données : PostgreSQL + PostGIS
- Cartographie : MapLibre GL JS + Martin (tuiles vectorielles)
- Frontend : Django Templates + Alpine.js + Tailwind CSS
- Infrastructure : Docker Compose

## Installation

1. Cloner le dépôt
2. Copier `.env.example` en `.env` et renseigner les valeurs (notamment `MAPTILER_KEY`, obtenable gratuitement sur maptiler.com)
3. Lancer : `docker compose up -d`
4. Appliquer les migrations : `docker compose exec web python manage.py migrate`
5. Créer un superutilisateur : `docker compose exec web python manage.py createsuperuser`
6. Importer les données de référence :