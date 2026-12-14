from django.shortcuts import render, redirect
from .forms import AuteurForm, LivreForm, LecteurForm
from .models import Auteur, Livre, Lecteur

def liste_livres(request):
 livres = Livre.objects.select_related('auteur').prefetch_related('lecteurs') #Permet de récupérer les auteurs et les lecteurs associés à chaque livre en une seule requête
 return render(request, 'library/liste_livres.html', {'livres': livres})

def liste_auteurs(request):
 auteurs = Auteur.objects.all()#Permet de récupérer tous les auteurs de la base de données
 return render(request, 'library/liste_auteurs.html', {'auteurs': auteurs})

def liste_lecteurs(request):
 lecteurs = Lecteur.objects.prefetch_related('livres') #Permet de récupérer les livres associés à chaque lecteur en une seule requête
 return render(request, 'library/liste_lecteurs.html', {'lecteurs': lecteurs})

#Permet de créer un nouvel auteur en utilisant le formulaire AuteurForm.
# Si le formulaire est valide, l'auteur est sauvegardé dans la base de données et l'utilisateur est redirigé vers la liste des auteurs. 
# Sinon, le formulaire est affiché à nouveau avec les erreurs de validation.
def creer_auteur(request):
    form = AuteurForm(request.POST or None)
    if form.is_valid():
        form.save() #permet de sauvegarder l'auteur dans la base de données
        return redirect('liste_auteurs')
    return render(request, 'library/formulaire.html',
    {'form': form, 'titre_page': 'Créer un auteur'})

#Permet de créer un nouveau livre en utilisant le formulaire LivreForm.
# Si le formulaire est valide, le livre est sauvegardé dans la base de données et l'utilisateur est redirigé vers la liste des livres. 
# Sinon, le formulaire est affiché à nouveau avec les erreurs de validation.
def creer_livre(request):
    form = LivreForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('liste_livres')
    return render(request, 'library/formulaire.html',
 {'form': form, 'titre_page': 'Créer un livre'})

#Permet de créer un nouveau lecteur en utilisant le formulaire LecteurForm.
def creer_lecteur(request):
    form = LecteurForm(request.POST or None)
    if form.is_valid():
        form.save() # sauvegarde aussi le ManyToMany
        return redirect('liste_lecteurs')
    return render(request, 'library/formulaire.html',
    {'form': form, 'titre_page': 'Créer un lecteur'})