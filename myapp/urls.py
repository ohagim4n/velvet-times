from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('lat',views.latest,name='latest'),
    
    path('login',views.user_login,name='login'),
    
    path('search',views.search,name='search'),
    
    path('profile',views.profile,name='profile'),
    path('profileform/',views.profileform,name='profileform'),
    
    path('cart',views.cart,name='cart'),
    path('add_cart/<int:id>/',views.add_cart,name='add_cart'),
    path('del_cart/<int:id>/',views.del_cart,name='del_cart'),
    
    path('user_reg',views.user_reg,name='user_reg'),
    
    path('increment/<int:id>/',views.increment,name='increment'),
    path('decrement/<int:id>/',views.decrement,name='decrement'),
    
    path('logout/', views.logoutUser, name="logout"),
    path('order_page/',views.order_page,name='order_page'),
    path('orders/<int:id>/',views.my_orders,name='order')

]

