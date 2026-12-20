from django.db import models


class Category(models.Model):
    name = models.CharField("название", max_length=100, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "категория"
        verbose_name_plural = "категории"

    def __str__(self) -> str:
        return self.name


class Document(models.Model):
    name = models.CharField("название", max_length=200)
    doc_type = models.CharField("тип", max_length=100, blank=True)
    volume = models.CharField("объем", max_length=100, blank=True)
    author = models.CharField("автор", max_length=150, blank=True)
    location = models.CharField("место хранения", max_length=200, blank=True)
    category = models.ForeignKey(
        Category,
        verbose_name="категория",
        related_name="documents",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    created_at = models.DateTimeField("добавлен", auto_now_add=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "документ"
        verbose_name_plural = "документы"

    def __str__(self) -> str:
        return self.name
