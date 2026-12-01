from django.shortcuts import render, redirect, get_object_or_404
from . models import * 

# from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .forms import CreateUserForm

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.utils.http import url_has_allowed_host_and_scheme
# Create your views here.

def home(request):
    return render(request,'home.html')

def latest(request):
    dict_data={
        'latest': Watch.objects.filter(catogary='latest'),
        'popular':Watch.objects.filter(catogary='popular')
        }
    return render(request,'latest.html',dict_data)


def search(request):
    product = []
    if request.method == 'POST':
        search = request.POST.get('search')
        if search :
            product = Watch.objects.filter(watch_name__icontains=search)

    return render(request,'search.html',{'product':product})


# def cart(request):
#     cart = {
#         'cart':Cart_add.objects.all()
#     }
#     return render(request,'cart.html',cart)



@login_required(login_url='login')
def cart(request):
    cart_items = Cart_add.objects.filter(user=request.user)

    grant_total = 0
    for i in cart_items:
        grant_total += (i.cart_product.watch_price or 0) * i.quantity

    dict_data = {
        'cart': cart_items,
        'total': grant_total
    }
    return render(request, 'cart.html', dict_data)




# def add_cart(request,id):
#     if request.method == 'POST':
#         product=Watch.objects.get(pk=id)
#         cart,created =Cart_add.objects.get_or_create(cart_product = product)
#         cart.quandity=1
#         cart.price =product.watch_price
#         cart.save() 
#         return redirect('cart')



@login_required(login_url='login')
def add_cart(request, id):
    if request.method == 'POST':
        product = get_object_or_404(Watch, pk=id)
        cart, created = Cart_add.objects.get_or_create(cart_product=product, user=request.user)

        if created:
            cart.quantity = 1
            cart.price = product.watch_price
        else:
            cart.quantity += 1
            cart.price = (product.watch_price or 0) * cart.quantity
        cart.save()
        return redirect('cart')
    return redirect('latest')



@login_required(login_url='login')
def del_cart(request, id):
    cart_product = get_object_or_404(Cart_add, pk=id, user=request.user)
    cart_product.delete()
    return redirect('cart')


@login_required(login_url='login')
def profile(request):
    user_name, create = Profile.objects.get_or_create(user=request.user)
    data = user_name
    dict_pro = {
        'data': data
    }
    return render(request, 'profile.html', dict_pro)


@login_required(login_url='login')
def profileform(request):
    if request.method == 'POST':
        email = request.POST['email']
        date = request.POST['date']
        location = request.POST['location']

        ob, created = Profile.objects.get_or_create(user=request.user)
        ob.e_mail = email
        ob.birth_date = date
        ob.location = location
        ob.save()

        return redirect('profile')
    return render(request, 'profileform.html')


def user_reg(request):
    if request == 'POST':
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request,f'Acoount created for {username} !')
            return redirect('login')
    else:
        form = CreateUserForm()     
    return render(request,'signup.html',{'form':form})




from django.contrib.auth.models import User

def user_reg(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        e = request.POST.get('email')
        p = request.POST.get('password')
        cp = request.POST.get('confirm_password')

        if p != cp:
            messages.error(request, "Passwords do not match!")
            return redirect('user_reg')
        
        if User.objects.filter(username=u).exists():
            messages.error(request, "Username already taken!")
            return redirect('user_reg')
        
        user = User.objects.create_user(username=u, email=e, password=p)
        user.save()
        
        login(request, user) 
        return redirect('login')
    return render(request, 'signup.html')




def user_login(request):
    next_url = request.GET.get('next') or request.POST.get('next')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
                    return redirect(next_url)
                return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})


def logoutUser(request):
    logout(request)
    return redirect('login')


@login_required(login_url='login')
def increment(request, id):
    if request.method == 'POST':
        product = get_object_or_404(Cart_add, id=id, user=request.user)
        product_price = product.cart_product.watch_price or 0
        watch_price = product.price or 0
        product.quantity += 1
        product.price = product_price + watch_price
        product.save()
    return redirect('cart')


@login_required(login_url='login')
def decrement(request, id):
    if request.method == 'POST':
        product = get_object_or_404(Cart_add, id=id, user=request.user)
        product.quantity -= 1
        product_price = product.cart_product.watch_price or 0
        watch_price = product.price or 0
        product.price = watch_price - product_price
        if product.quantity <= 1:
            product.quantity = 1
            product.price = product_price
        product.save()
    return redirect('cart')


@login_required(login_url='login')
def order_page(request):
    orderd_item = Orders.objects.filter(user=request.user)

    dict_order = {
        'order': orderd_item
    }

    return render(request, 'orders.html', dict_order)


@login_required(login_url='login')
def my_orders(request, id):
    if request.method == "POST":
        cart_item = get_object_or_404(Cart_add, id=id, user=request.user)
        Orders.objects.create(user=request.user, product=cart_item.cart_product)
        messages.success(request, "Order Confirmed Successfully!")
        return redirect('order_page')
    return redirect('cart')

