from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import Permission, User
from django.shortcuts import redirect, render

from .forms import AdminCreationForm, RegistrationForm


def register(request):
    if request.user.is_authenticated:
        return redirect("library:document_list")

    form = RegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Регистрация успешно завершена.")
        return redirect("library:document_list")
    return render(request, "users/register.html", {"form": form})


@login_required
@user_passes_test(lambda user: user.is_superuser)
def create_admin(request):
    form = AdminCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        admin_user = form.save(commit=False)
        admin_user.is_staff = True
        admin_user.save()
        admin_user.user_permissions.set(
            Permission.objects.filter(
                content_type__app_label__in=["library", "requests_app"]
            )
        )
        messages.success(
            request,
            f"Администратор {admin_user.username} создан.",
        )
        return redirect("users:create_admin")
    return render(request, "users/admin_create.html", {"form": form})


@login_required
@user_passes_test(lambda user: user.is_superuser)
def admin_list(request):
    admins = User.objects.filter(is_staff=True).order_by("username")
    return render(request, "users/admin_list.html", {"admins": admins})
