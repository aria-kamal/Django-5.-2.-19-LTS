from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="blog-index"),
    path('<str:categoryInput>/', views.categoryPost, name='blog-categoryPost'),
     path('post/<str:slugInput>/', views.singlePost, name='blog-categoryPost'),
]