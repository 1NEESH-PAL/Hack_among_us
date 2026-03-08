from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render

def home(request):
    return render(request, 'scanner.html')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('scanner.urls')),
    path('', home, name='home'),
]
