from django.urls import path
from .views import SignUpView
from django.contrib.auth import views as auth_view

app_name = 'users'

urlpatterns = [
    path('login/', auth_view.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', auth_view.LogoutView.as_view(), name='logout'),
    path('signup/', SignUpView.as_view(), name='signup'),
]