"""
URL configuration for config project.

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

from django.urls import path

from accounts.views import AccountView
from core.views import HomeView
from organizations.views import OrganizationView

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("auth/register", OrganizationView.as_view(), name="register"),
    path("auth/login", AccountView.as_view(), name="login"),
]
