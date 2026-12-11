from django.urls import path

from . import api_views

app_name = "api"


def route(url, view, name):
    return [path(url, view, name=name), path(url + "/", view)]


urlpatterns = []
urlpatterns += route("articles", api_views.ArticleListCreateAPIView.as_view(), "article_list")
urlpatterns += route("articles/<int:pk>", api_views.ArticleDetailAPIView.as_view(), "article_detail")
