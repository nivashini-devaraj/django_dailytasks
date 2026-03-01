from rest_framework import serializers
from .models import Customer, Product, Order


# -------------------------
# Customer Serializer
# -------------------------
class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = '__all__'


# -------------------------
# Product Serializer
# -------------------------
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


# -------------------------
# Order Serializer
# -------------------------
class OrderSerializer(serializers.ModelSerializer):

    # Nested customer (read)
    customer = CustomerSerializer(read_only=True)

    # Write customer using PK
    customer_id = serializers.PrimaryKeyRelatedField(
        queryset=Customer.objects.all(),
        source='customer',
        write_only=True
    )

    # Write products using PK
    product_ids = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(),
        many=True,
        source='products',
        write_only=True
    )

    # Display products using StringRelatedField
    products = serializers.StringRelatedField(many=True, read_only=True)

    class Meta:
        model = Order
        fields = [
            'id',
            'order_date',
            'status',
            'customer',
            'customer_id',
            'products',
            'product_ids',
        ]