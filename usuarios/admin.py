from django.contrib import admin
from django.contrib.auth.models import User

# Quitamos el modelo User del panel para forzar que el único
# camino de registro sea el endpoint /api/register/
admin.site.unregister(User)