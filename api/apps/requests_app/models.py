from django.conf import settings
from django.db import models

from apps.library.models import Document


class LibraryRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "На рассмотрении"
        APPROVED = "approved", "Одобрена"
        REJECTED = "rejected", "Отклонена"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="пользователь",
        related_name="library_requests",
        on_delete=models.CASCADE,
    )
    document = models.ForeignKey(
        Document,
        verbose_name="документ",
        related_name="requests",
        on_delete=models.CASCADE,
    )
    message = models.TextField("комментарий", blank=True)
    status = models.CharField(
        "статус",
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )
    created_at = models.DateTimeField("создана", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "запрос на документ"
        verbose_name_plural = "запросы на документы"

    def __str__(self) -> str:
        return f"{self.user}: {self.document}"
