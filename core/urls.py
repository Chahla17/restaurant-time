from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('menu/', views.menu, name='menu'),
    path('reservation/', views.reservation_view, name='reservation'),
    path('contacts/', views.contacts, name='contacts'),
    path('about/', views.about, name='about'),
]