from django.db import models


class PublishedAndCreatedAt(models.Model):
    id = models.BigAutoField(
        primary_key=True, verbose_name='Идентификатор',
    )
    is_published = models.BooleanField(
        verbose_name='Опубликовано',
        default=True,
        help_text='Снимите галочку, чтобы скрыть публикацию.'
    )
    created_at = models.DateTimeField(
        verbose_name='Добавлено',
        auto_now_add=True
    )

    class Meta:
        abstract = True
        ordering = ('created_at',)
