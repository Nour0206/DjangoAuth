from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views import generic
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
# Create your views here.
class SignUpView(generic.CreateView):
    form_class=UserCreationForm
    success_url=reverse_lazy('login')
    template_name='registration/signup.html'
# views.py
from django.views.generic import TemplateView

class ProfileView(PermissionRequiredMixin,LoginRequiredMixin,TemplateView):
    template_name = 'registration/profile.html'
    permission_required = 'auth.view_user'
