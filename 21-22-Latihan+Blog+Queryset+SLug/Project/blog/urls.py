from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='blog-index'),
    path('post/<slug:slugInput>/', views.detailPost, name='blog-detail'),
    path('category/<str:categoryInput>/', views.categoryPost, name='blog-category'),
]