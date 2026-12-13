from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.mixins import UserPassesTestMixin
from django.db.models import Q
from django.middleware.csrf import rotate_token
from django.shortcuts import redirect, render, get_object_or_404
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, FormView
from rest_framework import generics, permissions
from rest_framework.exceptions import ValidationError
from rest_framework_simplejwt.tokens import RefreshToken, TokenError

from .forms import ToyForm, RegisterForm, CheckoutForm
from .models import Toy, Order
from .permissions import AdminOrReadOnly, is_admin
from .serializers import ToySerializer, RegisterSerializer, OrderSerializer


class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = 'toys/register.html'
    success_url = reverse_lazy('login')


class LoginView(FormView):
    form_class = AuthenticationForm
    template_name = 'toys/login.html'
    success_url = reverse_lazy('toy_list')

    def form_valid(self, form):
        refresh = RefreshToken.for_user(form.get_user())
        self.request.session.cycle_key()
        rotate_token(self.request)
        self.request.session['access'] = str(refresh.access_token)
        self.request.session['refresh'] = str(refresh)
        if self.request.session.get('cart') and not form.get_user().is_staff:
            return redirect('cart')
        return super().form_valid(form)


class LogoutView(View):
    def post(self, request):
        if 'refresh' in request.session:
            try:
                RefreshToken(request.session['refresh']).blacklist()
            except TokenError:
                pass
        request.session.flush()
        return redirect('login')


class AdminRequiredMixin(UserPassesTestMixin):
    login_url = '/login/'

    def test_func(self):
        return is_admin(self.request.user)


class ToyListView(ListView):
    model = Toy
    template_name = 'toys/toy_list.html'

    def get_queryset(self):
        search = self.request.GET.get('q', '')
        return Toy.objects.filter(Q(name__icontains=search) |
                                  Q(category__icontains=search)).order_by('id')


class InventoryView(AdminRequiredMixin, ToyListView):
    template_name = 'toys/inventory.html'


class ToyDetailView(DetailView):
    model = Toy
    template_name = 'toys/toy_detail.html'


class AddToyView(AdminRequiredMixin, CreateView):
    model = Toy
    form_class = ToyForm
    template_name = 'toys/add_toy.html'
    success_url = reverse_lazy('toy_list')


class EditToyView(AdminRequiredMixin, UpdateView):
    model = Toy
    form_class = ToyForm
    template_name = 'toys/edit_toy.html'
    success_url = reverse_lazy('toy_list')


class DeleteToyView(AdminRequiredMixin, DeleteView):
    model = Toy
    template_name = 'toys/delete_toy.html'
    success_url = reverse_lazy('toy_list')


class CartView(View):
    def get(self, request, pk=None):
        cart = request.session.get('cart', {})
        toys = Toy.objects.filter(pk__in=cart)
        request.session["cart"] = {str(toy.pk): cart[str(toy.pk)] for toy in toys}
        total = 0
        for toy in toys:
            toy.quantity = cart[str(toy.pk)]
            toy.subtotal = toy.price * toy.quantity
            total += toy.price * toy.quantity
        return render(request, 'toys/cart.html', {
            'toys': toys, 'total': total, 'form': CheckoutForm()
        })

    def post(self, request, pk=None):
        toy = get_object_or_404(Toy, pk=pk)
        cart = request.session.get('cart', {})
        key = str(pk)
        action = request.POST.get('action')
        if action == 'add':
            quantity = min(cart.get(key, 0) + 1, toy.stock, 999)
        elif action == 'remove':
            quantity = cart.get(key, 0) - 1
        elif action == 'clear':
            quantity = 0
        else:
            return redirect('cart')
        if quantity > 0:
            cart[key] = quantity
        else:
            cart.pop(key, None)
        request.session['cart'] = cart
        return redirect('cart')


class CheckoutView(View):
    def post(self, request):
        if not request.user.is_authenticated:
            return redirect('login')
        cart = request.session.get('cart', {})
        items = [{'toy': key, 'quantity': value} for key, value in cart.items()]
        serializer = OrderSerializer(data={'address': request.POST.get('address'), 'items': items})
        try:
            serializer.is_valid(raise_exception=True)
            serializer.save(user=request.user)
        except ValidationError:
            return render(request, 'toys/error.html', status=400)
        request.session.pop('cart', None)
        return redirect('orders')


class OrderListView(ListView):
    template_name = 'toys/orders.html'

    def get(self, request, pk=None):
        if not request.user.is_authenticated:
            return redirect('login')
        return super().get(request)

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).order_by('-created')


class RegisterAPI(generics.CreateAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = RegisterSerializer


class ToyListAPI(generics.ListCreateAPIView):
    queryset = Toy.objects.all()
    serializer_class = ToySerializer
    permission_classes = [AdminOrReadOnly]


class ToyDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = Toy.objects.all()
    serializer_class = ToySerializer
    permission_classes = [AdminOrReadOnly]


class OrderAPI(generics.ListCreateAPIView):
    serializer_class = OrderSerializer

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).order_by('-created')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
