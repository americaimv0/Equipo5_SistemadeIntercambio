from django.shortcuts import render

def inicio(request):
    return render(request, 'inicio.html')

def Registro(request):
    if request.method == 'POST':
        nombre = request.POST.get ('nombre')
        ApellidoP = request.POST.get ('ApellidoP')
        ApellidoM = request.POST.get ('ApellidoM')
        Edad = request.POST.get ('Edad')
        Genero = request.POST.get ('Genero')
        print('Tus datos registrados son:')
        print('nombre', nombre)
        print('ApellidoP', ApellidoP)
        print('ApellidoM', ApellidoM)
        print('Edad', Edad)
        print('Genero', Genero)
    return render(request, 'Registro.html')


def Donacion(request):
    return render(request, 'Donacion.html')

def Intercambio(request):
    return render(request, 'Intercambio.html')

def Prestamo(request):
    return render(request, 'Prestamo.html')