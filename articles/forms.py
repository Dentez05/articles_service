from django import forms

from .models import Article


class ArticleForm(forms.ModelForm):
    """Форма создания и редактирования статьи."""

    class Meta:
        model = Article
        fields = ["title", "author", "text"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Название статьи"}),
            "author": forms.TextInput(attrs={"placeholder": "Ваше имя"}),
            "text": forms.Textarea(attrs={"rows": 12, "placeholder": "Текст статьи"}),
        }

    def clean_title(self):
        title = self.cleaned_data["title"].strip()
        if len(title) < 3:
            raise forms.ValidationError("Заголовок должен содержать не менее 3 символов.")
        return title

    def clean_text(self):
        text = self.cleaned_data["text"].strip()
        if len(text) < 10:
            raise forms.ValidationError("Текст статьи должен содержать не менее 10 символов.")
        return text
