from django.urls import path

from . import views

urlpatterns = [
    path("/firstPage", views.index, name="index"),
    path("/secondPage", views.DBout, name="DBout"),
    path("/thirdPage", views.TFL, name="TFLpage"),
]