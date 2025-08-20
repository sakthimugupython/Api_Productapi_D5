from django.shortcuts import render

from rest_framework import viewsets, filters
from .models import Product
from .serializers import ProductSerializer
from rest_framework.pagination import PageNumberPagination

class ProductPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    pagination_class = ProductPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'category']
    ordering_fields = ['price', 'name']
    ordering = ['name']

    def get_queryset(self):
        queryset = super().get_queryset()
        price = self.request.query_params.get('price')
        if price is not None:
            queryset = queryset.filter(price=price)
        return queryset
