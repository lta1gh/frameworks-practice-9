from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("users/", include("apps.users.urls")),
    path("requests/", include("apps.requests_app.urls")),
    path("", include("apps.library.urls")),
]
