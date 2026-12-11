from django.urls import path
from django .views.generic import ListView
from .views import index, ArtikelListView
from .models import Artikel

app_name = 'blog'

urlpatterns=[
	path('', ArtikelListView.as_view(), names='list'),
	# path('', index, ListView.as_view(mode= Artikel, name='list')),
]