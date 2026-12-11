from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('sosmed/', include('sosmed.urls')),
    path('admin/', admin.site.urls),
]
