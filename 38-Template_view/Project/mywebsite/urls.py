from django.contrib import admin
from django.urls import path
from django.views.generic.base import TemplateView 

from .views import IndexView, ContextView, ParameterView

urlpatterns = [
    path("parameter/<str:parameter>/", ParameterView.as_view(template_name="parameter.html")),
    path("context/", ContextView.as_view(template_name="context.html")),
    path("admin/", admin.site.urls),
    path("", IndexView.as_view(template_name="index.html")),
    path("default/", TemplateView.as_view(template_name="default.html")),
]

#  1. Jika halaman kita statis, tidak ada perubahan apapun,
#  maka kita lakukan templatevew pada urls.py