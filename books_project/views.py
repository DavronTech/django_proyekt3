from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return HttpResponse("Books Home Page")


def contact(request):
    return HttpResponse("Books Contact Page")

# Create your views here.
