from django.contrib import admin
from .models import Toy, Order, OrderItem
admin.site.register([Toy, Order, OrderItem])
