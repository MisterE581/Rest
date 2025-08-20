from .models import Product
from django_filters import FilterSet





class ProductFiter(FilterSet):
    class Meta:
        model = Product
        fields = {
            'category': ['exact'],
            'product_type': ['exact'],
            'price': ['gt', 'lt' ]


        }
