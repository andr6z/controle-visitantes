from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def index(request):
    
    context = {
        "nome_pagina": "Início da dashbord"
    }

    return render(request, "index.html", context)