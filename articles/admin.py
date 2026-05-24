from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet
from .models import Article, Scope, Tag


class ScopeInlineFormset(BaseInlineFormSet):
    def clean(self):
        super().clean()

        main_count = 0
        total_tags = 0

        for form in self.forms:
            if not form.cleaned_data:
                continue

            if form.cleaned_data.get("DELETE"):
                continue

            total_tags += 1
            if form.cleaned_data.get("is_main"):
                main_count += 1

        if total_tags > 0 and main_count != 1:
            if main_count == 0:
                raise ValidationError(
                    "У статьи должен быть выбран один основной раздел."
                )
            else:
                raise ValidationError(
                    "У статьи может быть только один основной раздел. "
                    f"Сейчас выбрано: {main_count}."
                )


class ScopeInline(admin.TabularInline):
    model = Scope
    formset = ScopeInlineFormset
    extra = 1


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ["title", "text", "published_at", "image"]
    inlines = [ScopeInline]


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ["name"]
