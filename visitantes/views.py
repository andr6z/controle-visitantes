from django.contrib import messages
from django.shortcuts import render, redirect
from visitantes.forms import VisitanteForm

def registrar_visitante(request):

    form = VisitanteForm()

    if request.method == "POST":
        form = VisitanteForm(request.POST)

        if form.is_valid():
            porteiro = getattr(request.user, 'porteiro', None) if request.user.is_authenticated else None
            if not request.user.is_authenticated:
                messages.error(request, 'É necessário estar autenticado para registrar um visitante.')
            elif porteiro is None:
                messages.error(request, 'O usuário autenticado não possui um porteiro vinculado.')
            else:
                visitante = form.save(commit=False)

                visitante.registrado_por = porteiro
                visitante.save()

                messages.success(request, 'Visitante registrado com sucesso!')

                return redirect('index')
    
    context = {
        'nome_pagina': 'Registrar Visitante',
        'form': form
    }

    return render(request, "registrar_visitante.html", context)