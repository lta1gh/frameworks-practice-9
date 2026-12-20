from django.urls import path

from . import views

app_name = "requests"

urlpatterns = [
    path("", views.request_list, name="request_list"),
    path(
        "documents/<int:document_id>/create/",
        views.request_document,
        name="request_document",
    ),
]
