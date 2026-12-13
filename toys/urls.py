from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenBlacklistView
from . import views

urlpatterns = [
    path('', views.ToyListView.as_view(), name='toy_list'),
    path('toys/<int:pk>/', views.ToyDetailView.as_view(), name='toy_detail'),
    path('inventory/', views.InventoryView.as_view(), name='inventory'),
    path('toys/add/', views.AddToyView.as_view(), name='add_toy'),
    path('toys/<int:pk>/edit/', views.EditToyView.as_view(), name='edit_toy'),
    path('toys/<int:pk>/delete/', views.DeleteToyView.as_view(), name='delete_toy'),
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.LogoutView.as_view(), name='logout'),
    path('cart/', views.CartView.as_view(), name='cart'),
    path('cart/<int:pk>/', views.CartView.as_view(), name='change_cart'),
    path('checkout/', views.CheckoutView.as_view(), name='checkout'),
    path('orders/', views.OrderListView.as_view(), name='orders'),
    path('api/register/', views.RegisterAPI.as_view()),
    path('api/login/', TokenObtainPairView.as_view()),
    path('api/refresh/', TokenRefreshView.as_view()),
    path('api/logout/', TokenBlacklistView.as_view()),
    path('api/toys/', views.ToyListAPI.as_view()),
    path('api/toys/<int:pk>/', views.ToyDetailAPI.as_view()),
    path('api/orders/', views.OrderAPI.as_view()),
]
