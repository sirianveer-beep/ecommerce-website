from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Q
from .models import Product, Category, Order, OrderItem
from .forms import CheckoutForm, RegisterForm

@login_required
def home(request):
    query = request.GET.get('q', '')
    category_slug = request.GET.get('category', '')
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query))
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    return render(request, 'store/home.html', {
        'products': products,
        'categories': categories,
        'query': query,
        'selected_category': category_slug,
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk, available=True)
    related = Product.objects.filter(category=product.category, available=True).exclude(pk=pk)[:4]
    return render(request, 'store/product_detail.html', {'product': product, 'related': related})


def cart_view(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    for pid, item in cart.items():
        subtotal = item['price'] * item['quantity']
        total += subtotal
        cart_items.append({
            'id': pid,
            'name': item['name'],
            'price': item['price'],
            'quantity': item['quantity'],
            'image': item.get('image', ''),
            'subtotal': subtotal,
        })
    return render(request, 'store/cart.html', {'cart_items': cart_items, 'total': total})


def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart = request.session.get('cart', {})
    pid = str(pk)
    if pid in cart:
        cart[pid]['quantity'] += 1
    else:
        cart[pid] = {
            'name': product.name,
            'price': float(product.price),
            'quantity': 1,
            'image': product.image.url if product.image else '',
        }
    request.session['cart'] = cart
    if request.GET.get('buy_now'):
        return redirect('checkout')
    messages.success(request, f'"{product.name}" added to cart!')
    return redirect(request.META.get('HTTP_REFERER', 'home'))


def remove_from_cart(request, pid):
    cart = request.session.get('cart', {})
    cart.pop(str(pid), None)
    request.session['cart'] = cart
    messages.info(request, 'Item removed from cart.')
    return redirect('cart')


def update_cart(request, pid):
    cart = request.session.get('cart', {})
    qty = int(request.POST.get('quantity', 1))
    if str(pid) in cart:
        if qty > 0:
            cart[str(pid)]['quantity'] = qty
        else:
            cart.pop(str(pid))
    request.session['cart'] = cart
    return redirect('cart')


@login_required
def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart')

    total = sum(item['price'] * item['quantity'] for item in cart.values())

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                user=request.user,
                full_name=form.cleaned_data['full_name'],
                email=form.cleaned_data['email'],
                phone=form.cleaned_data['phone'],
                address=form.cleaned_data['address'],
                city=form.cleaned_data['city'],
                pincode=form.cleaned_data['pincode'],
                total_price=total,
            )
            for pid, item in cart.items():
                try:
                    product = Product.objects.get(pk=int(pid))
                    OrderItem.objects.create(
                        order=order,
                        product=product,
                        quantity=item['quantity'],
                        price=item['price'],
                    )
                except Product.DoesNotExist:
                    pass
            request.session['cart'] = {}
            messages.success(request, f'Order #{order.id} placed successfully!')
            return redirect('order_detail', pk=order.id)
    else:
        form = CheckoutForm(initial={
            'full_name': request.user.get_full_name(),
            'email': request.user.email,
        })

    cart_items = [
        {'name': v['name'], 'quantity': v['quantity'], 'price': v['price'], 'subtotal': v['price'] * v['quantity']}
        for v in cart.values()
    ]
    return render(request, 'store/checkout.html', {'form': form, 'cart_items': cart_items, 'total': total})


@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'store/order_list.html', {'orders': orders})


@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'store/order_detail.html', {'order': order})


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created! Welcome to ShopEase.')
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'store/register.html', {'form': form})