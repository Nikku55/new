
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from django.views.decorators.csrf import csrf_exempt

from .models import Order , OrderItem
from .serializers import OrderSerializer


# ================== BASIC PAGES ==================

def home(request):
    return redirect('food')


def food(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, "food.html")


# ================== BILL PAGE ==================
# URL: /bill/<order_id>/

def bill_page(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    items = order.items.all()  # related_name se items fetch

    return render(request, 'bill.html', {
        'order': order,
        'items': items
    })

def update_order_info(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    if request.method == "POST":
        order.customer_name = request.POST.get("customer_name", order.customer_name)
        order.phone_number = request.POST.get("phone_number", order.phone_number)
        order.location = request.POST.get("location", order.location)
        order.save()
    return redirect('bill', order_id=order.id)


# ================== API ==================

@api_view(['POST'])
@csrf_exempt
@permission_classes([AllowAny])
def create_order(request):
    data = request.data
    total_price = data.get("total_price")
    items = data.get("items")

    order = Order.objects.create(total_price=total_price)
    for i in items:
        OrderItem.objects.create(
            order=order,
            product_name=i['product_name'],
            quantity=i['quantity'],
            price=i['price']
        )

    return Response({"success": True, "order_id": order.id})



@api_view(["GET"])
@permission_classes([IsAuthenticated])
def order_bill(request, order_id):
    try:
        order = Order.objects.get(id=order_id, user=request.user)
        serializer = OrderSerializer(order)
        return Response(serializer.data)
    except Order.DoesNotExist:
        return Response({"error": "Order not found"}, status=404)


# ================== AUTH ==================

def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        cpassword = request.POST.get('cpassword')

        if password != cpassword:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Registration successful")
        return redirect('login')

    return render(request, "register.html")


def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('food')

        messages.error(request, "Invalid credentials")
        return redirect('login')

    return render(request, "login.html")


def user_logout(request):
    logout(request)
    return redirect('login')


# ================== OTHER PAGES ==================

def menu(request):
    return render(request, "menu.html")


def about(request):
    return render(request, "about.html")


def contact(request):
    return render(request, "contact.html")

