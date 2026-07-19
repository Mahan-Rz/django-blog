from django.urls import path

from .views import (
    LoginAPIView,
    SignupAPIView,
    LogoutAPIView,
    RefreshAPIView,
    login_page,
    signup_page,
)

urlpatterns = [
    path("login-page/", login_page, name="login"),
    path("signup-page/", signup_page, name="signup"),
    path("login/", LoginAPIView.as_view(), name="api_login"),
    path("signup/", SignupAPIView.as_view(), name="api_signup"),
    path("logout/", LogoutAPIView.as_view(), name="api_logout"),
    path("refresh/", RefreshAPIView.as_view(), name="api_refresh"),
]