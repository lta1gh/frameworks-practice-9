from django.core.paginator import Paginator
from django.db.models import Count, F, Q
from django.shortcuts import get_object_or_404, render

from .models import Category, Document


def document_list(request):
    query = request.GET.get("q", "").strip()
    category_id = request.GET.get("category", "").strip()
    sort = request.GET.get("sort", "name").strip()
    authorless = request.GET.get("authorless") == "1"
    documents = Document.objects.select_related("category")

    if query:
        documents = documents.filter(
            Q(name__icontains=query)
            | Q(author__icontains=query)
            | Q(doc_type__icontains=query)
        )
    if category_id.isdigit():
        documents = documents.filter(category_id=int(category_id))
    if authorless:
        documents = documents.exclude(author="")

    sort_fields = {
        "name": "name",
        "author": "author",
        "category": "category__name",
        "doc_type": "doc_type",
    }
    sort_field = sort_fields.get(sort, "name")
    documents = documents.order_by(sort_field, "pk")

    paginator = Paginator(documents, 2)
    page_obj = paginator.get_page(request.GET.get("page"))
    categories = Category.objects.order_by("name")

    return render(
        request,
        "library/document_list.html",
        {
            "documents": page_obj,
            "page_obj": page_obj,
            "categories": categories,
            "query": query,
            "selected_category": category_id,
            "sort": sort,
            "authorless": authorless,
        },
    )


def document_detail(request, pk):
    document = get_object_or_404(
        Document.objects.select_related("category"),
        pk=pk,
    )
    return render(
        request,
        "library/document_detail.html",
        {"document": document},
    )


def statistics(request):
    threshold_text = request.GET.get("threshold", "").strip()
    threshold = int(threshold_text) if threshold_text.isdigit() else 0
    statistics_data = (
        Category.objects
        .annotate(
            category_name=F("name"),
            documents_count=Count("documents"),
        )
        .filter(documents_count__gt=threshold)
        .values("category_name", "documents_count")
        .order_by("-documents_count", "category_name")
    )
    documents_count = Document.objects.aggregate(
        documents_count=Count("id"),
    )["documents_count"]

    return render(
        request,
        "library/statistics.html",
        {
            "statistics": statistics_data,
            "threshold": threshold,
            "documents_count": documents_count,
        },
    )
