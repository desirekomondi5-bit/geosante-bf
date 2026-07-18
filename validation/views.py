from django.shortcuts import render
from django.contrib.auth.decorators import login_required


@login_required
def liste_contributions(request):
    return render(request, 'validation/liste.html')