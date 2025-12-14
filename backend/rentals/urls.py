from django.urls import path
from . import views

urlpatterns = [
    path("", views.car_list, name="car_list"),
    path("car/<int:pk>/", views.car_detail, name="car_detail"),
    path("car/<int:pk>/book/", views.booking_create, name="booking_create"),
    path("booking/success/", views.booking_success, name="booking_success"),
]

