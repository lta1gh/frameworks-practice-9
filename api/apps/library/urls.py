from django.urls import path

from . import views

app_name = "library"

urlpatterns = [
    path("", views.document_list, name="document_list"),
    path("statistics/", views.statistics, name="statistics"),
    path("documents/<int:pk>/", views.document_detail, name="document_detail"),
]
