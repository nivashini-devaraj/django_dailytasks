from django.core.management.base import BaseCommand
from d5mp1.models import Product
import random

class Command(BaseCommand):
    help = "Seed database with sample products"

    def handle(self, *args, **kwargs):

        Product.objects.all().delete()

        categories = ["Electronics", "Clothing", "Books", "Home", "Sports"]

        for i in range(1, 31):
            Product.objects.create(
                name=f"Product {i}",
                category=random.choice(categories),
                price=random.randint(100, 5000),
                description="Sample product description"
            )

        self.stdout.write(self.style.SUCCESS("30 Products Created Successfully"))
