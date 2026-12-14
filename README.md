# Bibliothèque Django

Application Django de gestion d'auteurs, de livres et de lecteurs.

## Lancer le projet

```powershell
git clone https://github.com/matCRN91/bibliotheque.git
cd bibliotheque
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Ouvrir ensuite http://127.0.0.1:8000/

L'admin est accessible sur http://127.0.0.1:8000/admin/
