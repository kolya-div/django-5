from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def ab(request):
    return HttpResponse('kolya')

def aj(request):
    return HttpResponse('ernazar')

def ak(request):
    return HttpResponse('kolya')