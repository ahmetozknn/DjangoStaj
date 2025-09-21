from django.urls import path
from .views import (
    register_page, register_api, login_view, logout_view, profile_page,
    update_profile, ProfileView, jwt_session_login
)
from rest_framework_simplejwt.views import TokenObtainPairView
urlpatterns = [
    path('register/', register_page, name='register_page'),
    path('login/', login_view, name='login_page'),
    path('profile/', profile_page, name='profile'),
    path('logout/', logout_view, name='logout'),


    path('api/register/', register_api, name='register_api'),
    path('api/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/update-profile/', update_profile, name='update-profile'),
    path('api/session-login/', jwt_session_login, name='jwt_session_login'),
    path('api/profile/', ProfileView.as_view(), name='profile_api'),
   
   
]
