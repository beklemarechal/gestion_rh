from django.contrib import admin
from django.urls import path, include  # <-- Ajoutez 'include' ici

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('rh.urls')),  # <-- Ajoutez cette ligne
]