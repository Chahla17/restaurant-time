from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Category(models.Model):
    """Категория блюд"""
    name = models.CharField('Название', max_length=100)
    slug = models.SlugField(unique=True)
    order = models.IntegerField('Порядок', default=0)
    
    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name

class Dish(models.Model):
    """Блюдо"""
    name = models.CharField('Название', max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категория')
    description = models.TextField('Описание', max_length=500, blank=True)
    price = models.DecimalField('Цена', max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])
    weight = models.IntegerField('Вес (грамм)', blank=True, null=True)
    is_available = models.BooleanField('Доступно', default=True)
    is_hit = models.BooleanField('Хит продаж', default=False)
    is_new = models.BooleanField('Новинка', default=False)
    image = models.ImageField('Фото блюда', upload_to='dishes/', blank=True, null=True)
    order = models.IntegerField('Порядок вывода', default=0)
    
    class Meta:
        verbose_name = 'Блюдо'
        verbose_name_plural = 'Блюда'
        ordering = ['category', 'order', 'name']
    
    def __str__(self):
        return f"{self.name} - {self.price} ₽"

class Table(models.Model):
    """Столик в ресторане"""
    HALL_CHOICES = [
        ('david', 'Давид (нижний)'),
        ('venus', 'Венера (верхний)'),
    ]
    
    number = models.CharField('Номер столика', max_length=10)
    capacity = models.IntegerField('Вместимость (человек)', validators=[MinValueValidator(1), MaxValueValidator(20)])
    hall = models.CharField('Зал', max_length=20, choices=HALL_CHOICES, default='david')
    is_available = models.BooleanField('Доступен для брони', default=True)
    
    class Meta:
        verbose_name = 'Столик'
        verbose_name_plural = 'Столики'
    
    def __str__(self):
        return f"Столик {self.number} ({self.capacity} чел.) - {self.get_hall_display()}"
    
    def is_free(self, date, time):
        """Проверяет, свободен ли столик в указанное время"""
        return not Reservation.objects.filter(
            table=self,
            date=date,
            time=time,
            status__in=['pending', 'confirmed']
        ).exists()

class Reservation(models.Model):
    """Бронь столика"""
    STATUS_CHOICES = [
        ('pending', 'Новая'),
        ('confirmed', 'Подтверждена'),
        ('completed', 'Завершена'),
        ('cancelled', 'Отменена'),
    ]
    
    HALL_CHOICES = [
        ('', 'Любой'),
        ('david', 'Нижний зал (Давид)'),
        ('venus', 'Верхний зал (Венера)'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Пользователь', null=True, blank=True)
    guest_name = models.CharField('Имя гостя', max_length=100, default='Гость')
    phone = models.CharField('Телефон', max_length=20, default='')
    email = models.EmailField('Email', default='')
    guests_count = models.IntegerField('Количество гостей', validators=[MinValueValidator(1), MaxValueValidator(20)], default=2)
    date = models.DateField('Дата')
    time = models.TimeField('Время')
    preferred_hall = models.CharField('Предпочитаемый зал', max_length=20, choices=HALL_CHOICES, blank=True)
    table = models.ForeignKey(Table, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Столик')
    special_requests = models.TextField('Особые пожелания', blank=True)
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField('Создано', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Бронь'
        verbose_name_plural = 'Брони'
        ordering = ['-date', '-time']
    
    def __str__(self):
        return f"{self.guest_name} - {self.date} {self.time}"

class Profile(models.Model):
    """Профиль пользователя (расширение стандартного User)"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name='Пользователь')
    phone = models.CharField('Телефон', max_length=20, blank=True)
    avatar = models.ImageField('Аватар', upload_to='avatars/', blank=True, null=True)
    birthday = models.DateField('Дата рождения', blank=True, null=True)
    bonus_points = models.IntegerField('Бонусные баллы', default=0)
    
    class Meta:
        verbose_name = 'Профиль'
        verbose_name_plural = 'Профили'
    
    def __str__(self):
        return f"Профиль {self.user.username}"

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Автоматически создает профиль при регистрации пользователя"""
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()

class RestaurantInfo(models.Model):
    """Информация о ресторане"""
    name = models.CharField('Название', max_length=200, default='TIME')
    address = models.CharField('Адрес', max_length=500)
    phone = models.CharField('Телефон', max_length=20)
    email = models.EmailField('Email')
    work_hours = models.CharField('Часы работы', max_length=200)
    instagram = models.URLField('Instagram', blank=True)
    telegram = models.URLField('Telegram', blank=True)
    logo = models.ImageField('Логотип', upload_to='logo/', blank=True, null=True)
    
    class Meta:
        verbose_name = 'Информация о ресторане'
        verbose_name_plural = 'Информация о ресторане'
    
    def __str__(self):
        return self.name

class Review(models.Model):
    """Отзыв"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Пользователь', null=True, blank=True)
    name = models.CharField('Имя', max_length=100)
    text = models.TextField('Текст отзыва')
    rating = models.IntegerField('Оценка', validators=[MinValueValidator(1), MaxValueValidator(5)], default=5)
    is_published = models.BooleanField('Опубликован', default=False)
    created_at = models.DateTimeField('Создано', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.rating}★"

class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новый'),
        ('cooking', 'Готовится'),
        ('ready', 'Готов'),
        ('delivered', 'Доставлен'),
        ('cancelled', 'Отменён'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    items = models.TextField('Блюда')  # JSON с блюдами
    total_price = models.DecimalField('Итого', max_digits=10, decimal_places=2)
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'

class CartItem(models.Model):
    """Товар в корзине"""
    session_key = models.CharField('Ключ сессии', max_length=100)
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE)
    quantity = models.IntegerField('Количество', default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Товар в корзине'
        verbose_name_plural = 'Товары в корзине'
    
    def get_total(self):
        return self.dish.price * self.quantity

class Order(models.Model):
    """Заказ"""
    STATUS_CHOICES = [
        ('new', '🆕 Новый'),
        ('cooking', '👨‍🍳 Готовится'),
        ('ready', '✅ Готов'),
        ('delivered', '🚚 Доставлен'),
        ('cancelled', '❌ Отменён'),
    ]
    
    PAYMENT_CHOICES = [
        ('cash', 'Наличными'),
        ('card', 'Картой онлайн'),
        ('qr', 'QR-код'),
    ]
    
    ORDER_TYPE = [
        ('delivery', 'Доставка'),
        ('pickup', 'Самовывоз'),
        ('hall', 'В зале'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    order_number = models.CharField('Номер заказа', max_length=20, unique=True)
    items = models.TextField('Блюда')
    total_price = models.DecimalField('Итого', max_digits=10, decimal_places=2)
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='new')
    payment_method = models.CharField('Способ оплаты', max_length=20, choices=PAYMENT_CHOICES, default='cash')
    order_type = models.CharField('Тип заказа', max_length=20, choices=ORDER_TYPE, default='delivery')
    
    # Контактные данные
    customer_name = models.CharField('Имя', max_length=100)
    customer_phone = models.CharField('Телефон', max_length=20)
    customer_email = models.EmailField('Email', blank=True)
    comment = models.TextField('Комментарий', blank=True)
    
    # Данные для доставки
    delivery_address = models.CharField('Адрес доставки', max_length=255, blank=True)
    entrance = models.CharField('Подъезд', max_length=10, blank=True)
    floor = models.CharField('Этаж', max_length=10, blank=True)
    apartment = models.CharField('Квартира', max_length=10, blank=True)
    intercom = models.CharField('Домофон', max_length=20, blank=True)
    delivery_time = models.TimeField('Время доставки', null=True, blank=True)
    
    # Данные для самовывоза
    pickup_time = models.TimeField('Время самовывоза', null=True, blank=True)
    
    # Данные для зала
    hall_date = models.DateField('Дата посещения', null=True, blank=True)
    hall_time = models.TimeField('Время посещения', null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Заказ #{self.order_number} - {self.customer_name}"