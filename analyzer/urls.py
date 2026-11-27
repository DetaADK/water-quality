from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),

    path(
        "evaluation/",
        views.evaluation_view,
        name="evaluation"
    ),
]