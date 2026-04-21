from django.urls import path
from users.views import home, sign_in, sign_out, sign_up

urlpatterns = [
    path("sign-up/", sign_up, name="sign_up"),
    path("sign-in/", sign_in, name="sign_in"),
    path("sign-out/", sign_out, name="sign_out"),
    path("home/", home, name="home"),
]