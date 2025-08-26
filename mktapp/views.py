from django.shortcuts import *
import requests
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from mktapp.models import *
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import *
from django.utils.timezone import now
from decimal import Decimal
from django.db.models import Q
from django.contrib import messages





# Create your views here.

@login_required(login_url='auth_view')
def home_view(request):
    categories = Category.objects.prefetch_related('products').all()
    for category in categories:
        category.products_matched = category.products.all()
    
    # Check if cart is empty
    is_cart_empty = not CartItem.objects.filter(user=request.user).exists()

    # Add a flag to indicate if this is the first visit after login
    show_welcome = request.session.pop('show_welcome', False)   
    return render(request, 'base.html', {'categories': categories, 'show_welcome': show_welcome, 'is_cart_empty': is_cart_empty})

    # return render(request, "base.html")

@csrf_protect
def auth_view(request):
    if request.user.is_authenticated:
        return redirect("home")  # Redirect logged-in users to home
    form_type=""
    if request.method=="POST":
        form_type = request.POST.get("form_type","")  # Get the form type
    if form_type == "login":
        username=request.POST.get("Username")
        password=request.POST.get("Password")
        user= authenticate(request,username=username, password=password)
        if user is not None:
            login(request,user)
            request.session['show_welcome'] = True  # Set the flag
            return redirect("home")
        else:
            return render(request,"login.html",{"error": "Invalid username or password"})
        
    elif form_type == "register":
        username=request.POST.get("Username")
        password=request.POST.get("Password")
        phone=request.POST.get("Ph.no")

        if User.objects.filter(username=username).exists():
                return render(request, "login.html", {"error": "Username already exists"})
        user = User.objects.create_user(username=username, password=password)
        # user.save()
        Useradd.objects.create(user=user, Phonenumber=phone)

        # user_profile = Useradd(Username=username, Phonenumber=phone, Password=password)
        # user_profile.save()

        return redirect("auth_view")
    
    return render(request,"login.html")

def logout_user(request):
    save_cart = request.GET.get('save_cart', 'false').lower() == 'true'

    if request.user.is_authenticated and not save_cart:
        # Delete all CartItem entries for this user
        CartItem.objects.filter(user=request.user).delete()
        
        # Optionally clear session variables if any (like preview data)
        request.session.flush()  # This clears all session data safely
    logout(request)
    return redirect("auth_view")



def contact(request):
    if request.method=="POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        Contact.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            subject=subject,
            message=message
        )

        messages.success(request, "Your message has been sent successfully!")
        # user=Contact(Name=name,Phonenumber=phone,Message=message)
        # user.save()
        return redirect("home")

    return render(request,"contact.html")


def buy_product(request):
    if request.method == "POST":
        product_id = request.POST.get("product_id")
        product = get_object_or_404(Product, id=product_id)
        return render(request, 'order.html', {'product': product})
    return redirect('home')  # or any fallback page

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        quantity = request.POST.get('quantity') or request.POST.get('custom_quantity')
        unit = request.POST.get('custom_unit') or product.unit

        if quantity:
            try:
                quantity = float(quantity)
                # Redirect to add_to_cart with quantity/unit via GET or hidden fields
                return redirect('add_to_cart', product_id=product.id, quantity=quantity, unit=unit)
            except ValueError:
                return render(request, 'order.html', {
                    'product': product,
                    'error': 'Please enter a valid number for quantity.'
                })

    return render(request, 'order.html', {'product': product})


@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        quantity = request.POST.get('quantity') or request.POST.get('custom_quantity')
        unit = request.POST.get('unit') or request.POST.get('custom_unit')
        if not quantity or unit=='none':
            return HttpResponse("No quantity provided", status=400)

        try:
            quantity = float(quantity)
        except ValueError:
            return HttpResponse("Invalid quantity", status=400)
        
        if unit == 'g':
            quantity = quantity / 1000  # Convert grams to kilograms

        cart_item, created = CartItem.objects.get_or_create(
            user=request.user,
            product=product,
            defaults={'quantity':quantity,'unit': 'kg' if unit in ['kg', 'g'] else 'pcs'}
        )
        if not created:
            cart_item.quantity += float(quantity)
            cart_item.save()
        return redirect('preview')  # or anywhere else

    return redirect('product_detail', product_id=product.id)
    
def preview_view(request):
    cart_items = CartItem.objects.filter(user=request.user)
    return render(request, 'preview.html', {'cart_items': cart_items})

def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, user=request.user)
    item.delete()
    return redirect('preview')

def generate_bill(request):
    
    cart_items = CartItem.objects.filter(user=request.user)
    if not cart_items.exists():
        return render(request, 'receipt.html', {'finalamount': 0})

    items = []
    totalprice = Decimal('0.00')  

    for i,item in enumerate(cart_items):
        converted_qty = Decimal(str(item.quantity))  # Already stored in kg/pcs
        Net_price=item.product.price
        price = item.product.price * converted_qty
        totalprice += price
        items.append({
            'sno': i+1,
            'name': item.product.name,
            'quantity': f"{converted_qty} {item.unit}",
            'n_pri':Net_price,
            'price': round(price, 2)
        })

    gst = round(totalprice * Decimal('0.05'), 2)  # 5% GST
    finalamount = round(totalprice + gst,2)

    if request.user.is_authenticated:
        try:
            user_profile = request.user.useradd
            username = request.user.username
            phone = request.user.useradd.Phonenumber
        except Useradd.DoesNotExist:
            username = request.user.username
            phone = "N/A"
    else:
        username = "Guest"
        phone = "N/A"

    context = {
        'name': username,
        'phone':phone,
        'date': now().strftime('%d-%m-%Y %H:%M:%S'),
        'items': items,
        'totalprice': totalprice,
        'gst': gst,
        'finalamount': finalamount,
        
    }
    return render(request, 'receipt.html', context)

def search_pd(request):
    query = request.GET.get('query','').strip() # 'q' is the name of the search field
    categories = Category.objects.prefetch_related('products').all()

    filtered_categories = []
    any_match_found = False  # Track if at least one match exists

    for category in categories:
        if query:
            category.products_matched = category.products.filter(
                Q(name__icontains=query) | Q(description__icontains=query)
            )
        else:
            category.products_matched = category.products.all()

        if category.products_matched.exists():
            category.matched_products = category.products_matched
            filtered_categories.append(category)
            any_match_found = True  # At least one match found

    return render(request,'base.html', {'categories': filtered_categories,
                                        'query': query,
                                        'show_toast': query and not any_match_found,  # show toast only if search fails
                                        'search_performed': bool(query),
                                        })
        
def edit_cart_item(request):
    if request.method == 'POST':
        item_id = request.POST.get('item_id')
        quantity = float(request.POST.get('quantity'))
        cart_item = get_object_or_404(CartItem, id=item_id, user=request.user)
        if quantity > 0.25:
            cart_item.quantity = float(quantity)
            cart_item.save()
    return redirect('preview')  # Replace with your actual cart view name



