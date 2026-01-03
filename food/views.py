from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def biriyani(request):
    return HttpResponse('i love Biriyani...')

def kabab(request):
    return HttpResponse('i love kabab...')

