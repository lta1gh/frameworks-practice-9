from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from apps.library.models import Document

from .forms import LibraryRequestForm
from .models import LibraryRequest


@login_required
def request_list(request):
    status = request.GET.get("status", "").strip()
    query = request.GET.get("q", "").strip()
    requests = LibraryRequest.objects.select_related("document", "user")
    if not request.user.is_staff:
        requests = requests.filter(user=request.user)
    if status in LibraryRequest.Status.values:
        requests = requests.filter(status=status)
    if query:
        requests = requests.filter(
            Q(document__name__icontains=query)
            | Q(document__author__icontains=query)
            | Q(user__username__icontains=query)
        )
    requests = requests.order_by("-created_at", "pk")

    paginator = Paginator(requests, 8)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(
        request,
        "requests_app/request_list.html",
        {
            "requests": page_obj,
            "page_obj": page_obj,
            "status": status,
            "query": query,
        },
    )


@login_required
def request_document(request, document_id):
    document = get_object_or_404(Document, pk=document_id)
    if request.method == "POST":
        form = LibraryRequestForm(request.POST)
        if form.is_valid():
            library_request = form.save(commit=False)
            library_request.document = document
            library_request.user = request.user
            library_request.save()
            messages.success(request, "Запрос отправлен.")
            return redirect("requests:request_list")
    else:
        form = LibraryRequestForm()
    return render(
        request,
        "requests_app/request_form.html",
        {"form": form, "document": document},
    )
