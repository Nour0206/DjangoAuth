from django.urls import path, include
from django.views.generic import TemplateView
from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView, PasswordChangeDoneView
from .views import SignUpView, ProfileView  # Only if you defined ProfileView in views.py

urlpatterns = [
    path('signup/', SignUpView.as_view(), name='signup'),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('login/', LoginView.as_view(template_name="registration/login.html"), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('change-password/', PasswordChangeView.as_view(template_name="registration/change_password.html"), name='change_password'),
    path('change-password/done/', PasswordChangeDoneView.as_view(template_name="registration/change_password_done.html"), name='change_password_done'),
]
