from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from apps.library.models import Document

from .models import LibraryRequest


class LibraryRequestTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="reader",
            password="strong-password",
        )
        self.document = Document.objects.create(name="Справочник")

    def test_request_is_created_for_logged_in_user(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse(
                "requests:request_document",
                kwargs={"document_id": self.document.pk},
            ),
            {"message": "Прошу предоставить документ"},
        )

        library_request = LibraryRequest.objects.get()
        self.assertEqual(library_request.user, self.user)
        self.assertEqual(library_request.document, self.document)
        self.assertRedirects(
            response,
            reverse("requests:request_list"),
        )

    def test_request_list_requires_login(self):
        response = self.client.get(reverse("requests:request_list"))

        self.assertRedirects(
            response,
            (
                f"{reverse('users:login')}?"
                f"next={reverse('requests:request_list')}"
            ),
        )

    def test_request_list_renders_status_include(self):
        LibraryRequest.objects.create(
            user=self.user,
            document=self.document,
            status=LibraryRequest.Status.APPROVED,
        )
        self.client.force_login(self.user)

        response = self.client.get(reverse("requests:request_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Одобрена")
        self.assertTemplateUsed(
            response,
            "requests_app/includes/request_card.html",
        )
        self.assertTemplateUsed(
            response,
            "requests_app/includes/request_status.html",
        )
