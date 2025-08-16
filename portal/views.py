from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.db import transaction
from .models import MobileInfo, Order
from .forms import OrderForm, RegistrationForm

import decimal

def home(request):
    q = request.GET.get('q', '')
    mobiles = MobileInfo.objects.all()
    if q:
        mobiles = mobiles.filter(name__icontains=q) | mobiles.filter(manufacturer__icontains=q)
    return render(request, 'portal/home.html', {'mobiles': mobiles, 'q': q})

def mobile_detail(request, pk):
    mobile = get_object_or_404(MobileInfo, pk=pk)
    return render(request, 'portal/mobile_detail.html', {'mobile': mobile})

@transaction.atomic
def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            messages.success(request, 'Account created!')
            return redirect('home')
    else:
        form = RegistrationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def buy_mobile(request, pk):
    mobile = get_object_or_404(MobileInfo, pk=pk)
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                customer=request.user.customerprofile,
                mobile=mobile,
                delivery_type=form.cleaned_data['delivery_type'],
                amount=mobile.price,
                status='pending'
            )
            return redirect('checkout', order_id=order.id)
    else:
        form = OrderForm()
    return render(request, 'portal/buy_mobile.html', {'mobile': mobile, 'form': form})

@login_required
def checkout(request, order_id):
    order = get_object_or_404(Order, id=order_id, customer=request.user.customerprofile)
    # Create Razorpay order in paise
    amount_paise = int(decimal.Decimal(order.amount) * 100)
    try:
        import razorpay
        client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
        rp_order = client.order.create(dict(amount=amount_paise, currency='INR', payment_capture=1, notes={'local_order_id': str(order.id)}))
        order.payment_ref = rp_order.get('id', '')
        order.save(update_fields=['payment_ref'])
        ctx = {
            'order': order,
            'razorpay_key_id': settings.RAZORPAY_KEY_ID,
            'rp_order_id': rp_order['id'],
            'amount_paise': amount_paise,
        }
    except Exception as e:
        messages.warning(request, f'Razorpay not configured: {e}. You can place Cash on Delivery.')
        ctx = {'order': order, 'razorpay_key_id': None, 'rp_order_id': None, 'amount_paise': amount_paise}
    return render(request, 'portal/checkout_razorpay.html', ctx)

@csrf_exempt
def payment_verify(request):
    if request.method == 'POST':
        import razorpay
        params = {
            'razorpay_payment_id': request.POST.get('razorpay_payment_id'),
            'razorpay_order_id': request.POST.get('razorpay_order_id'),
            'razorpay_signature': request.POST.get('razorpay_signature'),
        }
        local_order_id = request.POST.get('local_order_id')
        order = get_object_or_404(Order, id=local_order_id)
        client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
        try:
            client.utility.verify_payment_signature(params)
            order.status = 'paid'
            order.payment_ref = params['razorpay_payment_id']
            order.save(update_fields=['status','payment_ref'])
            messages.success(request, f'Payment successful for Order #{order.id}')
        except Exception as e:
            messages.error(request, f'Payment verification failed: {e}')
        return redirect('order_list')
    return redirect('home')

@login_required
def cod_confirm(request, order_id):
    order = get_object_or_404(Order, id=order_id, customer=request.user.customerprofile)
    order.status = 'processing'
    order.save(update_fields=['status'])
    messages.success(request, f'COD placed for Order #{order.id}')
    return redirect('order_list')

@login_required
def order_list(request):
    orders = Order.objects.filter(customer=request.user.customerprofile).order_by('-date')
    return render(request, 'portal/orders.html', {'orders': orders})
