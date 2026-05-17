from django.shortcuts import render

# Create your views here.

def lista(request):
    return render(request, 'flauta/lista.html')

def detalhe(request):
    return render(request, 'flauta/detalhe.html')