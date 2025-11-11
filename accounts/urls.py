from django.urls import path
from .views import *
from django.views.generic.base import TemplateView
from django.urls import include

urlpatterns = [
    path('signup/',SignUpView.as_view(),name='signup'),
    path('',TemplateView.as_view(template_name='home.html'),name='home'),
    path('accounts/',include('django.contrib.auth.urls')),
]
