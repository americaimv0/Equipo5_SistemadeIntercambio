from django.shortcuts import render

def inicio(request):
    return render(request, 'inicio.html') 

def formregistro(request):
    return render(request, 'formregistro.html')

def Donacion(request):
    return render(request, 'Donacion.html')

def Intercambio(request):
    return render(request, 'Intercambio.html')

def Prestamo(request):
    return render(request, 'Prestamo.html')