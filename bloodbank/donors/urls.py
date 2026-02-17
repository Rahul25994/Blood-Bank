from django.urls import path
from . import views
from .views import donor_list
urlpatterns = [
    path('', views.home, name='home'),
    path('donor/create/', views.donor_create, name='create_donor'),
    path('search/', views.search, name='search'),
    path('list/', donor_list, name='donor-list'),
]
