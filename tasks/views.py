from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse('This is home Page')


def contact(request):
    return HttpResponse('This is my contact Page')


def show_task(request):
    return HttpResponse('This is my show-task Page')