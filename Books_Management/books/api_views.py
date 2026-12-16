from django.db.models import Q
from rest_framework import viewsets

from .models import Book
from .serializers import BookSerializer


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.query_params.get('search', '').strip()
        publisher = self.request.query_params.get('publisher', '').strip()
        if publisher:
            queryset = queryset.filter(publisher=publisher)
        if search:
            queryset = queryset.filter(
                Q(book_name__icontains=search) | Q(author_name__icontains=search)
            )
        return queryset