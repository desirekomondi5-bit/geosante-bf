from django.shortcuts import render
from decouple import config


def afficher_carte(request):
    est_validateur = False
    est_authentifie = request.user.is_authenticated

    if est_authentifie and hasattr(request.user, 'profil'):
        est_validateur = request.user.profil.role in ['VALIDATEUR', 'ADMINISTRATEUR']

    return render(request, 'carte/index.html', {
        'maptiler_key': config('MAPTILER_KEY'),
        'est_validateur': est_validateur,
        'est_authentifie': est_authentifie,
    })