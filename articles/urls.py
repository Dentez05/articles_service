from django.urls import path
from django.views.generic import RedirectView

from . import views

app_name = "articles"


def route(url, view, name):
    """Адрес работает и без слэша в конце (как в задании), и со слэшем."""
    return [path(url, view, name=name), path(url + "/", view)]


urlpatterns = [
    path("", RedirectView.as_view(pattern_name="articles:list"), name="home"),
]
urlpatterns += route("articles", views.ArticleListView.as_view(), "list")
urlpatterns += route("articles/create", views.ArticleCreateView.as_view(), "create")
urlpatterns += route("articles/<int:pk>", views.ArticleDetailView.as_view(), "detail")
urlpatterns += route("articles/<int:pk>/edit", views.ArticleUpdateView.as_view(), "edit")
