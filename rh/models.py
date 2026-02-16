from django.db import models

class Employe(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    poste = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    date_embauche = models.DateField()

    def __str__(self):
        return f"{self.prenom} {self.nom}"

class Presence(models.Model):
    employe = models.ForeignKey(Employe, on_delete=models.CASCADE)
    date = models.DateField()
    arrivee = models.TimeField(null=True, blank=True)
    depart = models.TimeField(null=True, blank=True)
    
    PRESENT = 'P'
    ABSENT = 'A'
    RETARD = 'R'
    
    STATUT_CHOICES = [
        (PRESENT, 'Présent'),
        (ABSENT, 'Absent'),
        (RETARD, 'Retard'),
    ]
    
    statut = models.CharField(max_length=1, choices=STATUT_CHOICES, default=PRESENT)

    def __str__(self):
        return f"{self.employe} - {self.date}"