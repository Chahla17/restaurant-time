from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import Dish, Category, Reservation, RestaurantInfo, Review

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
            'instagram': 'https://instagram.com/time_restaurant',
            'telegram': 'https://t.me/time_restaurant',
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
    info = get_restaurant_info()
    context = {'categories': categories, 'info': info}
    return render(request, 'core/menu.html', context)

def reservation_view(request):
    info = get_restaurant_info()
    if request.method == 'POST':
        reservation = Reservation.objects.create(
            name=request.POST.get('name'),
            phone=request.POST.get('phone'),
            email=request.POST.get('email'),
            guests=request.POST.get('guests'),
            date=request.POST.get('date'),
            time=request.POST.get('time'),
            comment=request.POST.get('comment', '')
        )
        
        # Отправка email
        try:
            send_mail(
                subject=f'Бронь в ресторане TIME',
                message=f"""
Здравствуйте, {reservation.name}!

Ваша бронь в ресторане TIME подтверждена:
📅 Дата: {reservation.date}
⏰ Время: {reservation.time}
👥 Гостей: {reservation.guests}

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
        
        messages.success(request, f'{reservation.name}, спасибо! Столик забронирован.')
        return redirect('core:reservation')
    
    return render(request, 'core/reservation.html', {'info': info})

def contacts(request):
    info = get_restaurant_info()
    return render(request, 'core/contacts.html', {'info': info})

def about(request):
    info = get_restaurant_info()
    return render(request, 'core/about.html', {'info': info})