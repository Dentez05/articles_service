from django.db import models
from django.urls import reverse


class Article(models.Model):
    """Публикация (статья)."""

    title = models.CharField("Заголовок", max_length=200)
    author = models.CharField("Автор", max_length=100)
    text = models.TextField("Текст")
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)
    updated_at = models.DateTimeField("Дата изменения", auto_now=True)

    class Meta:
        verbose_name = "Статья"
        verbose_name_plural = "Статьи"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    @property
    def preview(self):
        """Первые 150 символов текста для списка статей."""
        if len(self.text) > 150:
            return self.text[:150] + "…"
        return self.text

    @property
    def was_edited(self):
        """True, если статью меняли после создания."""
        return (self.updated_at - self.created_at).total_seconds() > 1

    def get_absolute_url(self):
        return reverse("articles:detail", args=[self.pk])
