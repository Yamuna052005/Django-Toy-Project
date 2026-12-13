from django.db import transaction
from django.db.models import F
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import Toy, Order, OrderItem


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        extra_kwargs = {'password': {'write_only': True, 'trim_whitespace': False},
                        'email': {'required': True}}

    def validate(self, data):
        validate_password(data['password'], User(username=data['username'], email=data['email']))
        return data

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class ToySerializer(serializers.ModelSerializer):
    class Meta:
        model = Toy
        fields = '__all__'

    def validate_image(self, value):
        if value and not value.startswith('https://'):
            raise serializers.ValidationError('Use an HTTPS image URL.')
        return value


class ItemSerializer(serializers.ModelSerializer):
    toy = serializers.IntegerField(min_value=1, max_value=2**63-1)
    quantity = serializers.IntegerField(min_value=1, max_value=999)

    class Meta:
        model = OrderItem
        fields = ['toy', 'quantity', 'name', 'price']
        read_only_fields = ['name', 'price']


class OrderSerializer(serializers.ModelSerializer):
    items = ItemSerializer(many=True, allow_empty=False, max_length=100, write_only=True)
    lines = serializers.SerializerMethodField()

    def get_lines(self, order):
        return list(order.items.values('name', 'price', 'quantity'))

    class Meta:
        model = Order
        fields = ['id', 'address', 'items', 'lines', 'created', 'total']
        read_only_fields = ['total']

    @transaction.atomic
    def create(self, data):
        order = Order.objects.create(user=data['user'], address=data['address'], total=0)
        for item in sorted(data['items'], key=lambda row: row['toy']):
            qty = item['quantity']
            # One conditional update prevents selling more than the available stock.
            available = Toy.objects.filter(pk=item['toy'], stock__gte=qty)
            if not available.update(stock=F('stock') - qty):
                raise ValidationError('Stock changed. Check your bag and try again.')
            toy = Toy.objects.get(pk=item['toy'])
            OrderItem.objects.create(order=order, toy=toy, name=toy.name,
                                     price=toy.price, quantity=qty)
            order.total += toy.price * qty
        order.save()
        return order
