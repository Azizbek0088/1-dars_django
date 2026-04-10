"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.http import HttpRequest, HttpResponse


def home(request):
    return HttpResponse ('<h1>Salom Dunyo</h1>')

def about(request):
    return HttpResponse ('<h2 style="color: red;">Manzil: Alisher Navoiy 39-uy</h2>')

def contact(request):
    return HttpResponse ('<h3>Telefon raqam: +998900000000</h3>')

def full_name(request):
    return HttpResponse ('<h4>Toxir Toxirov</h4>')

def price(request):
    return HttpResponse ('<h5 style="color: green;">$100 000</h5>')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('about/', about),
    path('contact/', contact),
    path('full_name/', full_name),
    path('price/', price),

]
