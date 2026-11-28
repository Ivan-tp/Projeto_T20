from django.shortcuts import render,redirect,get_object_or_404

# Create your views here.
def lista_fichas(request):
    return render(request, 'lista.html')