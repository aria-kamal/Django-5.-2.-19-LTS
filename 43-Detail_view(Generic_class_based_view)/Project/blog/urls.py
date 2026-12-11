from django.urls import path
from django.views.generic import ListView, DetailView
from .models import Artikel
from .views import ArtikelListView, ArtikelDetailView

app_name = 'blog'

urlpatterns = [
    # path('detail/<slug:slug>/', DetailView.as_view(model=Artikel), name='detail'),
    path('detail/<slug:slug>/', ArtikelDetailView.as_view(model=Artikel), name='detail'),
    path('', ArtikelListView.as_view(), name='list'),
    path('<str:penulis>/', ArtikelListView.as_view(), name='list_penulis'),
]