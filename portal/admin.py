from django.contrib import admin
from .models import CustomerProfile, MobileInfo, Order

@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    list_display = ('user','contact_number','place','average_income')
    search_fields = ('user__username','user__first_name','user__last_name','place')

@admin.register(MobileInfo)
class MobileInfoAdmin(admin.ModelAdmin):
    list_display = ('name','manufacturer','price')
    search_fields = ('name','manufacturer')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id','customer','mobile','amount','status','delivery_type','date','payment_ref')
    list_filter = ('status','delivery_type')
    search_fields = ('customer__user__username','mobile__name','payment_ref')
