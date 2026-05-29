from django.contrib import admin
from django.urls import path, include
from tallere import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('prueba/', views.presentacion),
]