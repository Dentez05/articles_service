from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from .forms import ArticleForm
from .models import Article


class ArticleListView(ListView):
    """/articles — список статей."""

    model = Article
    template_name = "articles/article_list.html"
    context_object_name = "articles"
    paginate_by = 6


class ArticleDetailView(DetailView):
    """/articles/<id> — полный текст статьи."""

    model = Article
    template_name = "articles/article_detail.html"
    context_object_name = "article"


class ArticleCreateView(SuccessMessageMixin, CreateView):
    """/articles/create — создание статьи."""

    model = Article
    form_class = ArticleForm
    template_name = "articles/article_form.html"
    success_message = "Статья «%(title)s» опубликована."


class ArticleUpdateView(SuccessMessageMixin, UpdateView):
    """/articles/<id>/edit — редактирование статьи."""

    model = Article
    form_class = ArticleForm
    template_name = "articles/article_form.html"
    success_message = "Статья «%(title)s» сохранена."
