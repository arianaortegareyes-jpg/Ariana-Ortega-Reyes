from django.shortcuts import render

def presentacion(request):
    return render(request, 'inicio.html')