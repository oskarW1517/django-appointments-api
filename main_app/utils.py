from rest_framework.generics import get_object_or_404
from rest_framework.response import Response

from .serializers import *
from .models import *


def getProfils(request):
    profil = Profil.objects.all()                           # Pobiera wszystkie usługi
    serializer = Profil_Serializer(profil, many=True)          # Serializuje dane usług
    return Response(serializer.data)                           # Zwraca dane usług jako odpowiedź

def addProfil(request):
    serializer = Profil_Serializer(data=request.data)          # Tworzy instancję serializera dla usługi na podstawie przekazanych danych
    if serializer.is_valid():                                   # Sprawdza poprawność danych
        serializer.save()                                         # Zapisuje usługę
        return Response(serializer.data, status=201)              # Zwraca dane zapisanej usługi jako odpowiedź
    return Response(serializer.errors, status=400)              # Zwraca błędy walidacji

def getProfil(request, pk):
    profil = get_object_or_404(Profil, id=pk)                  # Pobiera usługę o określonym identyfikatorze (pk)
    serializer = Profil_Serializer(profil, many=False)          # Serializuje dane usługi
    return Response(serializer.data)                           # Zwraca dane usługi jako odpowiedź

def updProfil(request, pk):
    data = request.data                                          # Pobiera przekazane dane
    profil = get_object_or_404(Profil, id=pk)                     # Pobiera usługę o określonym identyfikatorze (pk)
    serializer = Profil_Serializer(instance=profil, data=data)    # Tworzy instancję serializera dla usługi na podstawie przekazanych danych i istniejącej usługi

    if serializer.is_valid():                                       # Sprawdza poprawność danych
        serializer.save()                                             # Zapisuje zaktualizowaną usługę
        return Response(serializer.data)                                # Zwraca dane zaktualizowanej usługi jako odpowiedź
    return Response(serializer.errors, status=400)                    # Zwraca błędy walidacji

def delProfil(request, pk):
    service = get_object_or_404(Profil, id=pk)                    # Pobiera usługę o określonym identyfikatorze (pk)
    service.delete()                                                 # Usuwa usługę
    return Response('Profil został usunięty')                       # Zwraca komunikat potwierdzający usunięcie usługi


def getLProfils(request):
    lprofil = LProfil.objects.all()
    serializer = LProfil_Serializer(lprofil, many=True)
    return Response(serializer.data)

def addLProfil(request):
    serializer = LProfil_Serializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

def getLProfil(request, pk):
    lprofil = get_object_or_404(LProfil, id=pk)
    serializer = LProfil_Serializer(lprofil, many=False)
    return Response(serializer.data)

def updLProfil(request, pk):
    data = request.data
    order = get_object_or_404(LProfil, id=pk)
    serializer = LProfil_Serializer(instance=order, data=data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)

def delLProfil(request, pk):
    order = get_object_or_404(LProfil, id=pk)
    order.delete()
    return Response('LProfil został usunięty')


def getWizytas(request):
    wizyta = Wizyta.objects.all()
    serializer = Wizyta_Serializer(wizyta, many=True)
    return Response(serializer.data)

def addWizyta(request):
    serializer = Wizyta_Serializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

def getWizyta(request, pk):
    wizyta = get_object_or_404(Wizyta, id=pk)
    serializer = Wizyta_Serializer(wizyta, many=False)
    return Response(serializer.data)

def updWizyta(request, pk):
    data = request.data
    wizyta = get_object_or_404(Wizyta, id=pk)
    serializer = Wizyta_Serializer(instance=wizyta, data=data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)

def delWizyta(request, pk):
    wizyta = get_object_or_404(Wizyta, id=pk)
    wizyta.delete()
    return Response('Wizyta została usunięta')


def getWizytaPresets(request):
    wizytapreset = WizytaPreset.objects.all()
    serializer = WizytaPreset_Serializer(wizytapreset, many=True)
    return Response(serializer.data)

def addWizytaPreset(request):
    serializer = WizytaPreset_Serializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

def getWizytaPreset(request, pk):
    wizytapreset = get_object_or_404(WizytaPreset, id=pk)
    serializer = WizytaPreset_Serializer(wizytapreset, many=False)
    return Response(serializer.data)

def updWizytaPreset(request, pk):
    data = request.data
    wizytapreset = get_object_or_404(WizytaPreset, id=pk)
    serializer = WizytaPreset_Serializer(instance=wizytapreset, data=data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)

def delWizytaPreset(request, pk):
    wizytapreset = get_object_or_404(WizytaPreset, id=pk)
    wizytapreset.delete()
    return Response('WizytaPreset został usunięty')