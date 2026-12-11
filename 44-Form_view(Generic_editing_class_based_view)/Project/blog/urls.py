from django.urls import path
from django.views.generic import (
    ListView, 
    DetailView, 
    FormView
    )
from .models import Artikel
from .views import (
    ArtikelListView, 
    ArtikelDetailView,
    ArtikelFormView,
    )
from .forms import ArtikelForm

app_name = 'blog'

urlpatterns = [
    path('create/', ArtikelFormView.as_view(), name='create'),
    # path('detail/<slug:slug>/', DetailView.as_view(model=Artikel), name='detail'),
    # path('create/', FormView.as_view(form_class=ArtikelForm, template_name='blog/create.html'), name='create'),
    path('detail/<slug:slug>/', ArtikelDetailView.as_view(model=Artikel), name='detail'),
    path('', ArtikelListView.as_view(), name='list'),
    path('<str:penulis>/', ArtikelListView.as_view(), name='list_penulis'),
]