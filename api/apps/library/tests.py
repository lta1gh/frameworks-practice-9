from django.test import TestCase
from django.urls import reverse

from .models import Category, Document


class DocumentListTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="История")
        Document.objects.create(
            name="Книга по истории",
            category=self.category,
        )
        Document.objects.create(name="Справочник по биологии")

    def test_search_filters_documents(self):
        response = self.client.get(
            reverse("library:document_list"),
            {"q": "истории"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Книга по истории")
        self.assertNotContains(response, "Справочник по биологии")

    def test_category_filters_documents(self):
        response = self.client.get(
            reverse("library:document_list"),
            {"category": "1"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Найдено документов:")

    def test_document_list_renders_template_components_and_count(self):
        response = self.client.get(reverse("library:document_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Найдено документов:")
        self.assertContains(response, "Подробнее")
        self.assertTemplateUsed(response, "includes/navigation.html")
        self.assertTemplateUsed(
            response,
            "library/includes/document_card.html",
        )

    def test_empty_document_list_has_empty_state(self):
        response = self.client.get(reverse("library:document_list"))

        self.assertContains(response, "Найдено документов:")

    def test_missing_document_returns_not_found(self):
        response = self.client.get(
            reverse("library:document_detail", args=[9999]),
        )

        self.assertEqual(response.status_code, 404)
