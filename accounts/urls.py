# creating urls which connect web endpoint to this code 

from django.urls import path
from .views import UserRegistrationView, LoginAPIView, ProfileAPIView, ChangePasswordAPIView, LogoutView
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path(
        #endpoint name
        'register/',
        UserRegistrationView.as_view(),
        name='user-register'
    ),

    path("login/", LoginAPIView.as_view(), name="login"),
# code to refresh the access token
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    path("profile/", ProfileAPIView.as_view(), name="profile"),

    path(
    "change-password/",
    ChangePasswordAPIView.as_view(),
    name="change_password"
    ),

    path('logout/', LogoutView.as_view(), name='logout'),
]


