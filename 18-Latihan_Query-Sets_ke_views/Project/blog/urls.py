from django.urls import path, include

from . import views

urlpatterns = [
	path('', views.index, name='blog-index'),
    path('blog/', views.blog, name='blog-blog'),
    path('jurnal/', views.jurnal, name='blog-jurnal'),
    path('berita/', views.berita, name='blog-berita'),
    path('unik/', views.unik, name='blog-unik'),
    path('gosip/', views.gosip, name='blog-gosip'),
]