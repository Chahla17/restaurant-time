from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from django.http import JsonResponse
from datetime import datetime
import json
import uuid
import csv
from django.http import HttpResponse
from django.contrib.admin.views.decorators import staff_member_required
from .models import Dish, Category, Reservation, RestaurantInfo, Review, Profile, Table, CartItem, Order
from .forms import RegistrationForm, LoginForm, ReservationForm, ReviewForm


def get_restaurant_info():
    """Получает или создает информацию о ресторане"""
    info, created = RestaurantInfo.objects.get_or_create(
        id=1,
        defaults={
            'name': 'TIME',
            'address': 'г Ржев, Ленинградское шоссе, 5а',
            'phone': '+7 (904) 010-07-80',
            'email': 'info@time-restaurant.ru',
            'work_hours': 'Вс-Чт: 12:00 - 22:00, Пт-Сб: 12:00 - 02:00',
            'instagram': 'https://instagram.com/time_rzhev',
            'telegram': 'https://t.me/time_rzhev',
        }
    )
    return info


def home(request):
    hits = Dish.objects.filter(is_hit=True, is_available=True)[:6]
    news = Dish.objects.filter(is_new=True, is_available=True)[:6]
    reviews = Review.objects.filter(is_published=True)[:5]
    info = get_restaurant_info()
    
    context = {
        'hits': hits,
        'news': news,
        'reviews': reviews,
        'info': info,
    }
    return render(request, 'core/home.html', context)


def menu(request):
    categories = Category.objects.prefetch_related('dish_set').all()
    context = {'categories': categories}
    return render(request, 'core/menu.html', context)


def register(request):
    if request.user.is_authenticated:
        return redirect('core:home')
    
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            phone = form.cleaned_data.get('phone')
            user.profile.phone = phone
            user.profile.save()
            
            login(request, user)
            messages.success(request, f'Добро пожаловать, {user.username}!')
            return redirect('core:home')
    else:
        form = RegistrationForm()
    
    return render(request, 'core/register.html', {'form': form})


def user_login(request):
    if request.user.is_authenticated:
        return redirect('core:home')
    
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'С возвращением, {username}!')
                return redirect('core:home')
    else:
        form = LoginForm()
    
    return render(request, 'core/login.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.info(request, 'Вы вышли из аккаунта')
    return redirect('core:home')


@login_required
def profile(request):
    user_reservations = Reservation.objects.filter(user=request.user).order_by('-date', '-time')
    info = get_restaurant_info()
    
    context = {
        'reservations': user_reservations,
        'info': info,
    }
    return render(request, 'core/profile.html', context)


@login_required
def edit_profile(request):
    if request.method == 'POST':
        request.user.first_name = request.POST.get('first_name', '')
        request.user.last_name = request.POST.get('last_name', '')
        request.user.email = request.POST.get('email', '')
        request.user.save()
        
        request.user.profile.phone = request.POST.get('phone', '')
        request.user.profile.save()
        
        messages.success(request, 'Профиль обновлен!')
        return redirect('core:profile')
    
    return render(request, 'core/edit_profile.html')


def reservation_view(request):
    info = get_restaurant_info()
    
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            
            if request.user.is_authenticated:
                reservation.user = request.user
            
            reservation.save()
            
            try:
                send_mail(
                    subject=f'Бронь в ресторане TIME',
                    message=f"""
Здравствуйте, {reservation.guest_name}!

Ваша бронь в ресторане TIME подтверждена:
📅 Дата: {reservation.date}
⏰ Время: {reservation.time}
👥 Гостей: {reservation.guests_count}

Ждём вас по адресу: г Ржев, Ленинградское шоссе, 5а

С уважением,
Ресторан TIME
                    """,
                    from_email=settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else None,
                    recipient_list=[reservation.email],
                    fail_silently=True,
                )
            except:
                pass
            
            messages.success(request, f'{reservation.guest_name}, спасибо! Столик забронирован.')
            return redirect('core:reservation')
    else:
        form = ReservationForm()
    
    return render(request, 'core/reservation.html', {'form': form, 'info': info})


def contacts(request):
    info = get_restaurant_info()
    return render(request, 'core/contacts.html', {'info': info})


def about(request):
    return render(request, 'core/about.html')


@login_required
def cancel_reservation(request, reservation_id):
    reservation = get_object_or_404(Reservation, id=reservation_id, user=request.user)
    reservation.status = 'cancelled'
    reservation.save()
    messages.success(request, 'Бронь отменена')
    return redirect('core:profile')


def get_available_tables(request):
    """API для получения доступных столиков"""
    date = request.GET.get('date')
    time = request.GET.get('time')
    hall = request.GET.get('hall', '')
    
    if not date or not time:
        return JsonResponse({'tables': []})
    
    tables = Table.objects.filter(is_available=True)
    if hall:
        tables = tables.filter(hall=hall)
    
    available_tables = []
    for table in tables:
        is_free = not Reservation.objects.filter(
            table=table,
            date=date,
            time=time,
            status__in=['pending', 'confirmed']
        ).exists()
        
        if is_free:
            available_tables.append({
                'id': table.id,
                'name': f'Столик {table.number}',
                'capacity': table.capacity,
                'hall': table.get_hall_display()
            })
    
    return JsonResponse({'tables': available_tables})


def get_cart(request):
    """Получить корзину"""
    session_key = request.session.session_key
    if not session_key:
        request.session.create()
        session_key = request.session.session_key
    
    cart_items = CartItem.objects.filter(session_key=session_key).select_related('dish')
    
    cart_data = []
    total = 0
    for item in cart_items:
        item_total = item.get_total()
        total += item_total
        cart_data.append({
            'id': item.id,
            'dish_id': item.dish.id,
            'name': item.dish.name,
            'price': float(item.dish.price),
            'quantity': item.quantity,
            'total': float(item_total),
            'image': item.dish.image.url if item.dish.image else None
        })
    
    return {
        'items': cart_data,
        'total': float(total),
        'count': cart_items.count()
    }


def cart_view(request):
    """Страница корзины"""
    cart = get_cart(request)
    return render(request, 'core/cart.html', {'cart': cart})


def add_to_cart(request):
    """Добавить в корзину"""
    if request.method == 'POST':
        dish_id = request.POST.get('dish_id')
        quantity = int(request.POST.get('quantity', 1))
        
        session_key = request.session.session_key
        if not session_key:
            request.session.create()
            session_key = request.session.session_key
        
        dish = get_object_or_404(Dish, id=dish_id, is_available=True)
        
        cart_item, created = CartItem.objects.get_or_create(
            session_key=session_key,
            dish=dish,
            defaults={'quantity': quantity}
        )
        
        if not created:
            cart_item.quantity += quantity
            cart_item.save()
        
        messages.success(request, f'{dish.name} добавлен в корзину')
        return redirect('core:menu')


def update_cart(request):
    """Обновить корзину"""
    if request.method == 'POST':
        item_id = request.POST.get('item_id')
        quantity = int(request.POST.get('quantity', 0))
        
        if quantity <= 0:
            CartItem.objects.filter(id=item_id).delete()
        else:
            cart_item = get_object_or_404(CartItem, id=item_id)
            cart_item.quantity = quantity
            cart_item.save()
        
        return JsonResponse({'success': True})


def remove_from_cart(request, item_id):
    """Удалить из корзины"""
    CartItem.objects.filter(id=item_id).delete()
    messages.success(request, 'Товар удалён из корзины')
    return redirect('core:cart')


def checkout_view(request):
    """Оформление заказа"""
    cart = get_cart(request)
    
    if cart['count'] == 0:
        messages.warning(request, 'Корзина пуста')
        return redirect('core:menu')
    
    if request.method == 'POST':
        order_number = f"TIME-{datetime.now().strftime('%Y%m%d%H%M%S')}-{uuid.uuid4().hex[:6].upper()}"
        
        order_type = request.POST.get('order_type')
        
        order = Order.objects.create(
            user=request.user if request.user.is_authenticated else None,
            order_number=order_number,
            items=json.dumps(cart['items'], ensure_ascii=False),
            total_price=cart['total'],
            customer_name=request.POST.get('customer_name'),
            customer_phone=request.POST.get('customer_phone'),
            customer_email=request.POST.get('customer_email', ''),
            payment_method=request.POST.get('payment_method'),
            order_type=order_type,
            comment=request.POST.get('comment', ''),
            
            # Данные для доставки
            delivery_address=request.POST.get('delivery_address', ''),
            entrance=request.POST.get('entrance', ''),
            floor=request.POST.get('floor', ''),
            apartment=request.POST.get('apartment', ''),
            intercom=request.POST.get('intercom', ''),
            delivery_time=request.POST.get('delivery_time') or None,
            
            # Данные для самовывоза
            pickup_time=request.POST.get('pickup_time') or None,
            
            # Данные для зала
            hall_date=request.POST.get('hall_date') or None,
            hall_time=request.POST.get('hall_time') or None,
        )
        
        # Очищаем корзину
        session_key = request.session.session_key
        CartItem.objects.filter(session_key=session_key).delete()
        
        messages.success(request, f'Заказ #{order_number} оформлен! Ожидайте звонка.')
        return redirect('core:order_success', order_id=order.id)
    
    return render(request, 'core/checkout.html', {'cart': cart})


def order_success(request, order_id):
    """Страница успешного заказа"""
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'core/order_success.html', {'order': order})


def cart_count_api(request):
    """API для получения количества товаров в корзине"""
    session_key = request.session.session_key
    if session_key:
        count = CartItem.objects.filter(session_key=session_key).count()
    else:
        count = 0
    return JsonResponse({'count': count})

def admin_orders_dashboard(request):
    if not request.user.is_staff:
        return redirect('core:home')
    
    from django.db.models import Count
    from datetime import datetime, timedelta
    
    new_orders = Order.objects.filter(status='new').count()
    cooking_orders = Order.objects.filter(status='cooking').count()
    ready_orders = Order.objects.filter(status='ready').count()
    cancelled_orders = Order.objects.filter(status='cancelled').count()
    recent_orders = Order.objects.order_by('-created_at')[:20]
    
    context = {
        'new_orders': new_orders,
        'cooking_orders': cooking_orders,
        'ready_orders': ready_orders,
        'cancelled_orders': cancelled_orders,
        'recent_orders': recent_orders,
    }
    return render(request, 'admin/orders_dashboard.html', context)

    import csv
from django.http import HttpResponse
from django.contrib.admin.views.decorators import staff_member_required

@staff_member_required
def export_reservations_csv(request):
    """Экспорт бронирований в CSV"""
    reservations = Reservation.objects.all().order_by('-date', '-time')
    
    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response['Content-Disposition'] = 'attachment; filename="reservations.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['ID', 'Имя', 'Телефон', 'Email', 'Гостей', 'Дата', 'Время', 'Зал', 'Статус', 'Дата создания'])
    
    for res in reservations:
        writer.writerow([
            res.id,
            res.guest_name,
            res.phone,
            res.email,
            res.guests_count,
            res.date.strftime('%d.%m.%Y'),
            res.time.strftime('%H:%M'),
            res.get_preferred_hall_display() if res.preferred_hall else 'Любой',
            res.get_status_display(),
            res.created_at.strftime('%d.%m.%Y %H:%M')
        ])
    
    return response

@staff_member_required
def export_orders_csv(request):
    """Экспорт заказов в CSV"""
    orders = Order.objects.all().order_by('-created_at')
    
    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response['Content-Disposition'] = 'attachment; filename="orders.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['№ заказа', 'Клиент', 'Телефон', 'Сумма', 'Тип', 'Способ оплаты', 'Статус', 'Дата', 'Адрес', 'Комментарий'])
    
    for order in orders:
        writer.writerow([
            order.order_number,
            order.customer_name,
            order.customer_phone,
            float(order.total_price),
            order.get_order_type_display(),
            order.get_payment_method_display(),
            order.get_status_display(),
            order.created_at.strftime('%d.%m.%Y %H:%M'),
            order.delivery_address,
            order.comment
        ])
    
    return response

def add_review(request):
    """Добавление отзыва"""
    if request.method == 'POST':
        name = request.POST.get('name')
        rating = request.POST.get('rating')
        text = request.POST.get('text')
        photo = request.FILES.get('photo')
        
        review = Review.objects.create(
            user=request.user if request.user.is_authenticated else None,
            name=name,
            rating=rating,
            text=text,
            photo=photo,
            is_published=False
        )
        
        messages.success(request, 'Спасибо за отзыв! Он будет опубликован после модерации.')
        return redirect('core:home')
    
    return render(request, 'core/add_review.html')

def hall_scheme(request):
    """Схема залов"""
    from .models import Table
    david_tables = Table.objects.filter(hall='david')
    venus_tables = Table.objects.filter(hall='venus')
    
    context = {
        'david_tables': david_tables,
        'venus_tables': venus_tables,
    }
    return render(request, 'core/hall_scheme.html', context)

def about(request):
    reviews = Review.objects.filter(is_published=True)[:6]
    context = {'reviews': reviews}
    return render(request, 'core/about.html', context)

def add_review(request):
    """Добавление отзыва"""
    if request.method == 'POST':
        name = request.POST.get('name')
        rating = request.POST.get('rating')
        text = request.POST.get('text')
        photo = request.FILES.get('photo')
        
        review = Review.objects.create(
            user=request.user if request.user.is_authenticated else None,
            name=name,
            rating=rating,
            text=text,
            photo=photo,
            is_published=False
        )
        
        messages.success(request, 'Спасибо за отзыв! Он будет опубликован после модерации.')
        return redirect('core:about')
    
    return render(request, 'core/add_review.html')

import csv
from django.http import HttpResponse
from django.contrib.admin.views.decorators import staff_member_required

@staff_member_required
def export_reservations_csv(request):
    """Экспорт бронирований в CSV"""
    from .models import Reservation
    
    reservations = Reservation.objects.all().order_by('-date', '-time')
    
    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response['Content-Disposition'] = 'attachment; filename="reservations.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['ID', 'Имя', 'Телефон', 'Email', 'Гостей', 'Дата', 'Время', 'Зал', 'Статус', 'Дата создания'])
    
    for res in reservations:
        writer.writerow([
            res.id,
            res.guest_name,
            res.phone,
            res.email,
            res.guests_count,
            res.date.strftime('%d.%m.%Y'),
            res.time.strftime('%H:%M'),
            res.get_preferred_hall_display() if res.preferred_hall else 'Любой',
            res.get_status_display(),
            res.created_at.strftime('%d.%m.%Y %H:%M')
        ])
    
    return response

@staff_member_required
def export_orders_csv(request):
    """Экспорт заказов в CSV"""
    from .models import Order
    
    orders = Order.objects.all().order_by('-created_at')
    
    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response['Content-Disposition'] = 'attachment; filename="orders.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['№ заказа', 'Клиент', 'Телефон', 'Сумма', 'Тип', 'Способ оплаты', 'Статус', 'Дата', 'Адрес', 'Комментарий'])
    
    for order in orders:
        writer.writerow([
            order.order_number,
            order.customer_name,
            order.customer_phone,
            float(order.total_price),
            order.get_order_type_display(),
            order.get_payment_method_display(),
            order.get_status_display(),
            order.created_at.strftime('%d.%m.%Y %H:%M'),
            order.delivery_address,
            order.comment
        ])
    
    return response