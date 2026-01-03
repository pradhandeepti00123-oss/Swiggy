from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def chips(request):
    return HttpResponse("Lay's")

def chocolate(request):
    return HttpResponse('Dairy Milk')