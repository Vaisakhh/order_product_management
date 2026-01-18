from django.urls import path
from .views import (
    RegisterView,
    LoginView,
    UserManagementView,
    AdminCreateView,
)

urlpatterns = [
     
    path("register/", RegisterView.as_view(), name="user-register"),
    path("login/", LoginView.as_view(), name="user-login"),
 
    path("customers/", UserManagementView.as_view(), name="customer-list"),

    path("admin/create/", AdminCreateView.as_view(), name="admin-create"),
]
