from django import forms
from .models import Auteur, Livre, Lecteur


class AuteurForm(forms.ModelForm):
    class Meta:
        model = Auteur
        fields = ['nom', 'prenom']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control'}),
        }


class LivreForm(forms.ModelForm):
    class Meta:
        model = Livre
        fields = ['titre', 'date_publication', 'auteur']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control'}),
            'date_publication': forms.NumberInput(attrs={'class': 'form-control'}),
            'auteur': forms.Select(attrs={'class': 'form-select'}),
        }


class LecteurForm(forms.ModelForm):
    class Meta:
        model = Lecteur
        fields = ['nom', 'livres']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'livres': forms.SelectMultiple(attrs={'class': 'form-select', 'size': 6}),
        }