from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    path('mobiles/<int:pk>/', views.mobile_detail, name='mobile_detail'),
    path('buy/<int:pk>/', views.buy_mobile, name='buy_mobile'),
    path('checkout/<int:order_id>/', views.checkout, name='checkout'),
    path('payment/verify/', views.payment_verify, name='payment_verify'),
    path('cod/<int:order_id>/', views.cod_confirm, name='cod_confirm'),

    path('orders/', views.order_list, name='order_list'),
]
