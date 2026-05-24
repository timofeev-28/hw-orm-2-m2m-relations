from django.db import models


class Tag(models.Model):
    name = models.CharField(max_length=50, verbose_name="Раздел")

    class Meta:
        verbose_name = "Тег"
        verbose_name_plural = "Теги"

    def __str__(self):
        return self.name


class Article(models.Model):
    title = models.CharField(max_length=256, verbose_name="Название")
    text = models.TextField(verbose_name="Текст")
    published_at = models.DateTimeField(verbose_name="Дата публикации")
    image = models.ImageField(
        null=True,
        blank=True,
        verbose_name="Изображение",
    )
    tags = models.ManyToManyField(
        Tag, related_name="articles", through="Scope"
    )

    class Meta:
        verbose_name = "Статья"
        verbose_name_plural = "Статьи"
        ordering = ["-published_at"]

    def __str__(self):
        return self.title


class Scope(models.Model):
    article = models.ForeignKey(
        Article, on_delete=models.CASCADE, related_name="scopes"
    )
    tag = models.ForeignKey(
        Tag, on_delete=models.CASCADE, related_name="article_links"
    )
    is_main = models.BooleanField(default=False, verbose_name="Основной")

    class Meta:
        ordering = ["-is_main", "tag__name"]
        verbose_name = "Связь статьи и тега"
        verbose_name_plural = "Связи статей и тегов"
        unique_together = [["article", "tag"]]

    def __str__(self):
        mark = " ★" if self.is_main else ""
        return f"{self.tag.name}{mark}"
