from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_livres, name='liste_livres'),
    path('auteurs/', views.liste_auteurs, name='liste_auteurs'),
    path('lecteurs/', views.liste_lecteurs, name='liste_lecteurs'),
    path('auteurs/nouveau/', views.creer_auteur, name='creer_auteur'),
    path('livres/nouveau/', views.creer_livre, name='creer_livre'),
    path('lecteurs/nouveau/', views.creer_lecteur, name='creer_lecteur'),
]