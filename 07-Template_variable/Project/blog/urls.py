from django.urls import path

from . import views

urlpatterns = [
	path('', views.index, name='blog-index'),
	path('cerita/',views.cerita, name='blog-cerita'),
	path('news/',views.news, name='blog-news'),
]