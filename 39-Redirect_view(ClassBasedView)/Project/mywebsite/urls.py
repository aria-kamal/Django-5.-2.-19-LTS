from django.contrib import admin
from django.urls import path
from django.views.generic.base import TemplateView, RedirectView

from .views import HomeView, HomeRedirectView, HomeUserView

urlpatterns = [
    path('home/<str:user>/', HomeRedirectView.as_view(), name='home_redirect'),
    path('home', HomeView.as_view(), name='home_view'),
    path('rumah/', RedirectView.as_view(pattern_name='index'), name='rumah'),
    path('home/', RedirectView.as_view(url='/'), name='home'),
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='index.html'), name='index'),
    path('<str:user>/', HomeUserView.as_view(), name='home_user'),
]
