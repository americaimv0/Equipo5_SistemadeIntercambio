
from django.contrib import admin
from django.urls import path
from practica import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.inicio, name='inicio'),
    path('inicio/', views.inicio, name='inicio'),
    path('Registro/', views.Registro, name='registro'),
    path('Donacion/', views.Donacion, name='donacion'),
    path('Intercambio/', views.Intercambio, name='intercambio'),
    path('Prestamo/', views.Prestamo, name='prestamo'),
]
