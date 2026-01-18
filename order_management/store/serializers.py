from rest_framework import serializers
from .models import Product, Order, OrderItem
from django.db import transaction

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"




class OrderItemInputSerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)

    class Meta:
        fields = ("product_id", "quantity", "created_at")


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemInputSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ("id", "user", "total_amount", "created_at", "items")
        read_only_fields = ("user", "total_amount")





class OrderCreateSerializer(serializers.Serializer):
    items = OrderItemInputSerializer(many=True)

    def validate_items(self, items):
        if not items:
            raise serializers.ValidationError("Order must contain at least one item")
        return items

    @transaction.atomic
    def create(self, validated_data):
        user = self.context["request"].user
        items_data = validated_data["items"]

        total_amount = 0
        order = Order.objects.create(user=user, total_amount=0)

        for item in items_data:
            product = Product.objects.select_for_update().get(
                id=item["product_id"]
            )

            if product.stock < item["quantity"]:
                raise serializers.ValidationError(
                    f"Insufficient stock for {product.name}"
                )

            product.stock -= item["quantity"]
            product.save()

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=item["quantity"],
                price=product.price
            )

            total_amount += product.price * item["quantity"]

        order.total_amount = total_amount
        order.save()

        return order