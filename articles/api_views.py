from rest_framework import generics

from .models import Article
from .serializers import ArticleSerializer


class ArticleListCreateAPIView(generics.ListCreateAPIView):
    """GET /api/articles — список, POST /api/articles — создание."""

    queryset = Article.objects.all()
    serializer_class = ArticleSerializer


class ArticleDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    """GET, PUT, PATCH, DELETE /api/articles/<id>."""

    queryset = Article.objects.all()
    serializer_class = ArticleSerializer
