"""
URL configuration for monprojet project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
"""from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)"""
from notes.views import health_check, trigger_error

urlpatterns = [
    path('admin/', admin.site.urls),
    #path('api/', include("users.urls")),

    # Nos URLs d'API
    # Nous préfixons toutes nos URLs d'API avec 'api/' pour une meilleure organisation
    #path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    #path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Si vous avez d'autres URLs d'API dans votre application 'users', vous pouvez les inclure ici
    path('api/', include('users.urls')),
    path('api/', include('notes.urls')),
    path('api/', include('blog.urls')),
    path('health/', health_check, name='health_check'),
    path('error/', trigger_error, name='trigger_error'), # Ajoutez la route de test
]
