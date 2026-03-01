from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    discounted_price = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = ['name', 'price', 'stock','discounted_price']

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Price must be greater than zero."
            )
        return value
    

    def get_discounted_price(self, obj):
        discount_rate = 0.10  
        return obj.price * (1 - discount_rate)