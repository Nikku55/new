       

from rest_framework import serializers
from .models import Order, OrderItem


# ================= ORDER ITEM =================
class OrderItemSerializer(serializers.ModelSerializer):
    subtotal = serializers.SerializerMethodField()

    class Meta:
        model = OrderItem
        fields = [
            "product_name",
            "quantity",
            "price",
            "subtotal",
        ]

    def get_subtotal(self, obj):
        return obj.quantity * obj.price


# ================= ORDER =================
class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)
    order_id = serializers.IntegerField(source="id", read_only=True)

    class Meta:
        model = Order
        fields = [
            "order_id",
            "total_price",
            "items",
            "created_at",
        ]

    def create(self, validated_data):
        items_data = validated_data.pop("items")

        # 🔹 Order create
        order = Order.objects.create(
            total_price=validated_data.get("total_price", 0)
        )

        # 🔹 Order items create
        total = 0
        for item in items_data:
            subtotal = item["quantity"] * item["price"]
            total += subtotal

            OrderItem.objects.create(
                order=order,
                product_name=item["product_name"],
                quantity=item["quantity"],
                price=item["price"]
            )

        # 🔹 Auto update total_price (safe)
        order.total_price = total
        order.save()

        return order
