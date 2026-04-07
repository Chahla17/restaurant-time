from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('menu/', views.menu, name='menu'),
    path('reservation/', views.reservation_view, name='reservation'),
    path('contacts/', views.contacts, name='contacts'),
    path('about/', views.about, name='about'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('reservation/cancel/<int:reservation_id>/', views.cancel_reservation, name='cancel_reservation'),
    path('api/available-tables/', views.get_available_tables, name='api_available_tables'),
    
    # Корзина
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/', views.add_to_cart, name='add_to_cart'),
    path('cart/update/', views.update_cart, name='update_cart'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkout_view, name='checkout'),
    path('order/success/<int:order_id>/', views.order_success, name='order_success'),
    path('api/cart-count/', views.cart_count_api, name='cart_count_api'),
    
    # Отзывы и схема зала
    path('add-review/', views.add_review, name='add_review'),
    path('hall-scheme/', views.hall_scheme, name='hall_scheme'),
    
    # Экспорт
    path('export-reservations/', views.export_reservations_csv, name='export_reservations'),
    path('export-orders/', views.export_orders_csv, name='export_orders'),
]