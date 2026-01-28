from django.urls import path
from . import views
from django.contrib import admin

urlpatterns = [
    # ================= AUTH =================
    path('food/admin/', admin.site.urls), 
    path('', views.user_login, name='login'),             # Default → login page
    path('login/', views.user_login, name='user_login'),  # Explicit login URL
    path('register/', views.register, name='register'),
    path('logout/', views.user_logout, name='logout'),

    # ================= PAGES =================
    path('food/', views.food, name='food'),
    path('menu/', views.menu, name='menu'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),

    # ================= ORDER PAGES =================
   

    # ================= APIs =================
    path('api/order/', views.create_order, name='api_create_order'),             # Create order (POST)
    path('api/bill/<int:order_id>/', views.order_bill, name='api_order_bill'),  # Get bill (JSON or template)

     path('bill/<int:order_id>/', views.bill_page, name='bill_page'),
     path('order/<int:order_id>/update-info/', views.update_order_info, name='update_order_info'),
]
