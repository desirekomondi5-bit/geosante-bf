from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import InscriptionForm


def inscription(request):
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('carte')
    else:
        form = InscriptionForm()

    return render(request, 'comptes/inscription.html', {'form': form})