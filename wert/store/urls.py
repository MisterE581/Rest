from .views import CategoryViewSet, ProductViewSet, ProductImageViewSet
from django.urls import path, include
from rest_framework import routers
router = routers.SimpleRouter()
router.register(r'category', CategoryViewSet, basename='categories')
router.register(r'product', ProductViewSet, basename='products')
router.register(r'product_images', ProductImageViewSet, basename='product_images')


urlpatterns = [
    path('', include(router.urls))


    ]
