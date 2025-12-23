import stripe
from django.conf import settings
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.urls import reverse
from .models import Item

# Configure Stripe
stripe.api_key = settings.STRIPE_SECRET_KEY

def item_detail(request, id):
    """Display item details and buy button."""
    item = get_object_or_404(Item, id=id)
    context = {
        'item': item,
        'stripe_public_key': settings.STRIPE_PUBLIC_KEY,
    }
    return render(request, 'items/item_detail.html', context)

def create_checkout_session(request, id):
    """Create a Stripe Checkout session for the specified item."""
    item = get_object_or_404(Item, id=id)
    
    try:
        checkout_session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'usd',
                    'product_data': {
                        'name': item.name,
                        'description': item.description,
                    },
                    'unit_amount': int(item.price * 100),  # Convert to cents
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url=request.build_absolute_uri(reverse('success')) + '?session_id={CHECKOUT_SESSION_ID}',
            cancel_url=request.build_absolute_uri(reverse('cancel')),
        )
        return JsonResponse({'id': checkout_session.id})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def success(request):
    """Display success page after successful payment."""
    return render(request, 'items/success.html')

def cancel(request):
    """Display cancel page if payment is cancelled."""
    return render(request, 'items/cancel.html')
