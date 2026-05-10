# sales/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # ── Part 1 views ──────────────────────────────────────
    path('products/',              views.product_list,   name='product_list'),
    path('products/<int:pk>/',     views.product_detail, name='product_detail'),
    path('orders/',                views.order_list,     name='order_list'),

    # ── Part 2 views ──────────────────────────────────────
    path('orders/mine/',           views.my_orders,      name='my_orders'),
    path('orders/new/',            views.create_order,   name='create_order'),
    path('orders/<int:pk>/items/', views.add_item,       name='add_item'),

    # ── Part 5 (Bonus) ────────────────────────────────────
    path('orders/<int:pk>/cancel/', views.cancel_order,  name='cancel_order'),  # ✅ បន្ថែម
]

# Full URL examples:
# GET  /sales/orders/new/             → blank order form
# POST /sales/orders/new/             → creates order, redirects to add-items page
# GET  /sales/orders/3/items/         → add items to order #3
# POST /sales/orders/3/items/         → save a line item OR mark order as paid
# POST /sales/orders/3/cancel/        → cancel order #3, redirect to order list