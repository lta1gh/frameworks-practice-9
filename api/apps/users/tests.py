from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class UserAccessTests(TestCase):
    def test_registration_creates_regular_user_and_logs_them_in(self):
        response = self.client.post(
            reverse("users:register"),
            {
                "username": "reader",
                "email": "reader@example.com",
                "password1": "Strong-password-493!",
                "password2": "Strong-password-493!",
            },
        )

        user = User.objects.get(username="reader")
        self.assertFalse(user.is_staff)
        self.assertRedirects(response, reverse("library:document_list"))
        self.assertIn("_auth_user_id", self.client.session)

    def test_only_superuser_can_create_admin(self):
        regular_user = User.objects.create_user(
            username="reader",
            password="not-a-secret",
        )
        self.client.force_login(regular_user)

        response = self.client.post(
            reverse("users:create_admin"),
            {
                "username": "new-admin",
                "email": "admin@example.com",
                "password1": "Strong-password-493!",
                "password2": "Strong-password-493!",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(User.objects.filter(username="new-admin").exists())

    def test_superuser_creates_staff_with_library_permissions(self):
        root = User.objects.create_superuser(
            username="root",
            email="root@example.com",
            password="strong-password",
        )
        self.client.force_login(root)

        response = self.client.post(
            reverse("users:create_admin"),
            {
                "username": "librarian",
                "email": "librarian@example.com",
                "password1": "Strong-password-493!",
                "password2": "Strong-password-493!",
            },
        )

        librarian = User.objects.get(username="librarian")
        self.assertTrue(librarian.is_staff)
        self.assertFalse(librarian.is_superuser)
        self.assertTrue(librarian.has_perm("library.add_document"))
        self.assertTrue(
            librarian.has_perm("requests_app.change_libraryrequest")
        )
        self.assertRedirects(response, reverse("users:create_admin"))
