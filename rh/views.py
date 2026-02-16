from django.shortcuts import render
from .models import Employe, Presence
from datetime import date

def accueil(request):
    # On récupère tous les employés
    employes = Employe.objects.all()
    
    # On récupère les présences d'aujourd'hui
    presences_aujourdhui = Presence.objects.filter(date=date.today())
    
    # On envoie les données à la page HTML
    return render(request, 'accueil.html', {
        'employes': employes,
        'presences': presences_aujourdhui
    })