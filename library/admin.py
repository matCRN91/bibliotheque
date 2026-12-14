from django.contrib import admin
from .models import Livre, Auteur, Lecteur

admin.site.register(Livre)
admin.site.register(Auteur)
admin.site.register(Lecteur)
