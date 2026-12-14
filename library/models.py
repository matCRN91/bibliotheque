from django.db import models

class Auteur(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.prenom} {self.nom}"

    
class Livre(models.Model):
    titre = models.CharField(max_length=100)
    date_publication = models.PositiveIntegerField()
    auteur = models.ForeignKey(
        Auteur, on_delete=models.CASCADE, related_name ='livres',

    )
    def __str__(self):
        return f"{self.titre}"

class Lecteur(models.Model):
    nom = models.CharField(max_length=100)
    livres = models.ManyToManyField(Livre, related_name='lecteurs', blank=True)

    def __str__(self):
        return f"{self.nom}"