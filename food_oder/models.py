


from django.db import models
from django.contrib.auth.models import User

class Order(models.Model):
    # 🔹 kis user ne order kiya
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    # 🔹 bill ke liye extra info
    customer_name = models.CharField(max_length=100, blank=True)
    
    location = models.CharField(max_length=200, blank=True)
    total_price = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - ₹{self.total_price}"


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        related_name="items",
        on_delete=models.CASCADE
    )

    product_name = models.CharField(max_length=100)
    quantity = models.IntegerField()
    price = models.IntegerField()

    # 🔹 bill ke liye auto subtotal
    def subtotal(self):
        return self.quantity * self.price

    def __str__(self):
        return self.product_name


