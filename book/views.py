from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend


from .models import Book, Category
from .serializers import BookSerializer, CategorySerializer

    
class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    


class BookViewSet(ModelViewSet):
    queryset = Book.objects.select_related('category').defer('name')
    # queryset = Book.objects.prefetch_related('category').only('name', 'author')
    serializer_class = BookSerializer
