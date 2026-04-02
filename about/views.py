from django.shortcuts import render
from django.http import HttpResponse
def index(request):
    return render (request,'about/index.html')

def about(request):
    return HttpResponse(request,'about/about.html')
