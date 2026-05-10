# sales/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages                      # ✅ បន្ថែម
from django.db import transaction
from django.core.exceptions import ValidationError
from .models import Product, Order, OrderItem
from .forms import OrderItemForm


@login_required
def product_list(request):
    products = Product.objects.filter(is_active=True)
    return render(request, 'sales/product_list.html', {'products': products})


@login_required
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'sales/product_detail.html', {'product': product})


@login_required
def order_list(request):
    orders = Order.objects.all()
    return render(request, 'sales/order_list.html', {
        'orders': orders,
        'page_title': 'ការបញ្ជាទិញទាំងអស់',
    })


@login_required
def my_orders(request):
    orders = Order.objects.filter(cashier=request.user)
    return render(request, 'sales/order_list.html', {
        'orders': orders,
        'page_title': 'ការបញ្ជាទិញរបស់ខ្ញុំ',
    })


@login_required
def create_order(request):
    order = Order.objects.create(
        cashier=request.user,
        status='open',
    )
    return redirect('add_item', pk=order.pk)


@login_required
def add_item(request, pk):
    order = get_object_or_404(Order, pk=pk)

    # ✅ ភារកិច្ច 5 — ត្រួតពិនិត្យ order status មុននឹងអនុញ្ញាតបន្ថែម item
    if order.status != 'open':
        messages.error(request, f"មិនអាចបន្ថែម item បានទេ។ Order នេះត្រូវបាន «{order.get_status_display()}»។")
        return redirect('order_list')

    if request.method == 'POST':
        if 'mark_paid' in request.POST:
            order.status = 'paid'
            order.save()
            return redirect('order_list')

        item_form = OrderItemForm(request.POST)
        if item_form.is_valid():
            item            = item_form.save(commit=False)
            item.order      = order
            item.unit_price = item.product.price

            try:
                with transaction.atomic():
                    item.save()
                    product = Product.objects.select_for_update().get(pk=item.product.pk)
                    if product.stock < item.quantity:
                        raise ValidationError("Stock មិនគ្រប់គ្រាន់")
                    product.stock -= item.quantity
                    product.save()
            except ValidationError as e:
                item_form.add_error('quantity', e)
            else:
                return redirect('add_item', pk=order.pk)

    else:
        item_form = OrderItemForm()

    return render(request, 'sales/add_item.html', {
        'order': order,
        'item_form': item_form,
        'items': order.items.select_related('product'),
    })


# ✅ ភារកិច្ច 5 — Cancel Order view
@login_required
def cancel_order(request, pk):
    order = get_object_or_404(Order, pk=pk)

    if request.method == 'POST':
        order.status = 'cancelled'
        order.save()
        messages.success(request, "Order ត្រូវបានលុបចោលដោយជោគជ័យ។")
        return redirect('order_list')

    # GET request — redirect ត្រឡប់វិញដោយសុវត្ថិភាព
    return redirect('add_item', pk=order.pk)