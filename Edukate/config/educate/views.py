from django.shortcuts import render

# Create your views here.


def index(request):
    return render(request, "edukate/index.html")

def about(request):
    return render(request, "edukate/about.html")

def course(request):
    return render(request, "edukate/course.html")

def detail(request):
    return render(request, "edukate/detail.html")

def contact(request):
    return render(request, "edukate/contact.html")