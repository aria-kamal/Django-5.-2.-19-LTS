from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index),
    path('<int:input>/', views.angka),
    path('<int:tahun>/<int:bulan>/<int:hari>/', views.tanggal),
    path('<str:page>/', views.link),
]

# Kode di bawah menggunakan versi regex dengan meng-import 're-path'

# from django.contrib import admin
# from django.urls import path, re_path
# from . import views

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', views.index),
#     re_path(r'^(?P<input>[0-9]+)/$', views.angka),
# ]