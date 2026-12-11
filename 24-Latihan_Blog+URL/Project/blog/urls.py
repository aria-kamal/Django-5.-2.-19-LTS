from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.index, name='index'),
    path('post/<slug:slugInput>/', views.detailPost, name='detail'),
    path('category/<str:categoryInput>/', views.categoryPost, name='category'),
]