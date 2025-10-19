from django.shortcuts import render, redirect
from .models import Product, Order, OrderItem
import stripe
import os
from dotenv import load_dotenv
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

# Load .env
load_dotenv()
stripe.api_key = os.getenv("STRIPE_SECRET_KEY")


@login_required(login_url='login')
def shop(request):
    products = Product.objects.all()
    orders = Order.objects.filter(paid=True, user=request.user).order_by('-id')  # only paid orders of logged-in user

    if request.method == "POST":
        order = Order.objects.create(paid=False, user=request.user)
        line_items = []

        for product in products:
            quantity = int(request.POST.get(f"quantity_{product.id}", 0))
            if quantity > 0:
                OrderItem.objects.create(order=order, product=product, quantity=quantity)
                line_items.append({
                    'price_data': {
                        'currency': 'inr',
                        'product_data': {'name': product.name},
                        'unit_amount': int(product.price * 100),
                    },
                    'quantity': quantity,
                })

        if line_items:  # only create Stripe session if at least one item
            session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=line_items,
                mode='payment',
                success_url=request.build_absolute_uri('/') + f'?order_id={order.id}&success=1',
                cancel_url=request.build_absolute_uri('/'),
            )
            return redirect(session.url)
        else:
            order.delete()  # delete empty order
            return redirect('/')  # nothing selected, back to shop

    # Payment success handle
    order_id = request.GET.get('order_id')
    success = request.GET.get('success')
    if order_id and success == '1':
        try:
            order = Order.objects.get(id=order_id)
            order.paid = True
            order.save()
        except Order.DoesNotExist:
            pass

    return render(request, 'payments/shop.html', {
        'products': products,
        'orders': orders
    })


def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # auto-login after signup
            messages.success(request, "Account created successfully! You are now logged in.")
            return redirect('shop')  # redirect to shop page
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})
