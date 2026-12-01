from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Category, Order

def home(request):
    products = Product.objects.filter(is_available=True).order_by('-created_at')
    categories = Category.objects.all()
    context = {
        'products': products,
        'categories': categories,
    }
    return render(request, 'store/home.html', context)

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        total_price = product.price * quantity
        
        order = Order.objects.create(
            product=product,
            quantity=quantity,
            total_price=total_price,
            sender_name=request.POST.get('sender_name'),
            sender_phone=request.POST.get('sender_phone'),
            recipient_name=request.POST.get('recipient_name'),
            recipient_phone=request.POST.get('recipient_phone'),
            shipping_address=request.POST.get('shipping_address'),
            delivery_date=request.POST.get('delivery_date'),
            delivery_time_slot=request.POST.get('delivery_time_slot'),
            card_message=request.POST.get('card_message', ''),
        )
        return redirect('order_success', order_id=order.id)

    return render(request, 'store/product_detail.html', {'product': product})

def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'store/order_success.html', {'order': order})