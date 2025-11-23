from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('metals.urls')),
    path('oidc/', include('mozilla_django_oidc.urls')),
]
