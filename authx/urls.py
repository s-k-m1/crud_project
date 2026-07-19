from django.urls import path

from .views import registerPage, loginPage, logoutFun, profilePage, changePasswordPage
from django.contrib.auth import views

urlpatterns = [
    path("register", registerPage, name="register_page"),
    path("login/", loginPage, name='login_page'),
    path("logout/", logoutFun, name='logout_page'),
    path("profile/", profilePage, name="profile_page"),
    path("change-password/", changePasswordPage, name="change_password_page"),
    #================== reset(forgot) password ===============================
    path('password_reset/', views.PasswordResetView.as_view(template_name="auth/PasswordResetView.html"), name='password_reset'),
    path('password_reset_done/', views.PasswordResetDoneView.as_view(template_name="auth/PasswordResetDoneView.html"), name='password_reset_done'),
    path('password_reset_confirm/<uidb64>/<token>/',views.PasswordResetConfirmView.as_view(template_name="auth/PasswordResetConfirmView.html"), name='password_reset_confirm'),
    path('password_reset_complete/', views.PasswordResetCompleteView.as_view(template_name="auth/PasswordResetCompleteView.html"), name='password_reset_complete'),



]
