from django.db import models



class Category(models.Model):
    category_image = models.ImageField(upload_to='cat_images')
    category_name =models.CharField(max_length=20, unique=True)

    def str(self):
        return self.category_name


class Product(models.Model):
    product_name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)
    price = models.PositiveIntegerField()
    article_number = models.PositiveIntegerField(unique=True)
    description = models.TextField(verbose_name='Тушундурмо')
    video = models.FileField(upload_to='product_videos/', null=True)
    product_type = models.BooleanField()


    def str(self):
        return self.product_name


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='product_images')

