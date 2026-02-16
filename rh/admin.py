from django.contrib import admin
from .models import Employe, Presence

# Configuration pour afficher joliment les employés
class EmployeAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'poste', 'email')
    search_fields = ('nom', 'prenom') # Permet de chercher un employé

# Configuration pour les présences
class PresenceAdmin(admin.ModelAdmin):
    list_display = ('employe', 'date', 'arrivee', 'depart', 'statut')
    list_filter = ('date', 'statut') # Permet de filtrer par date

admin.site.register(Employe, EmployeAdmin)
admin.site.register(Presence, PresenceAdmin)