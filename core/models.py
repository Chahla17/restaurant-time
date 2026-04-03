from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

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
    description = models.TextField('Описание', max_length=500)
    price = models.DecimalField('Цена', max_digits=8, decimal_places=2)
    weight = models.IntegerField('Вес (грамм)', blank=True, null=True)
    is_available = models.BooleanField('Доступно', default=True)
    is_hit = models.BooleanField('Хит', default=False)
    is_new = models.BooleanField('Новинка', default=False)
    image = models.ImageField('Фото', upload_to='dishes/', blank=True, null=True)
    
    class Meta:
        verbose_name = 'Блюдо'
        verbose_name_plural = 'Блюда'
        ordering = ['category', 'name']
    
    def __str__(self):
        return f"{self.name} - {self.price} ₽"

class Reservation(models.Model):
    """Бронь столика"""
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('confirmed', 'Подтверждена'),
        ('cancelled', 'Отменена'),
        ('completed', 'Завершена'),
    ]
    
    name = models.CharField('Имя', max_length=100)
    phone = models.CharField('Телефон', max_length=20)
    email = models.EmailField('Email')
    guests = models.IntegerField('Количество гостей', validators=[MinValueValidator(1), MaxValueValidator(20)])
    date = models.DateField('Дата')
    time = models.TimeField('Время')
    comment = models.TextField('Комментарий', blank=True)
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField('Создано', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Бронь'
        verbose_name_plural = 'Брони'
        ordering = ['-date', '-time']
    
    def __str__(self):
        return f"{self.name} - {self.date} {self.time} ({self.guests} чел.)"

class RestaurantInfo(models.Model):
    """Информация о ресторане"""
    name = models.CharField('Название', max_length=200, default='Наш Ресторан')
    address = models.CharField('Адрес', max_length=500)
    phone = models.CharField('Телефон', max_length=20)
    email = models.EmailField('Email')
    work_hours = models.CharField('Часы работы', max_length=200)
    instagram = models.URLField('Instagram', blank=True)
    telegram = models.URLField('Telegram', blank=True)
    
    class Meta:
        verbose_name = 'Информация о ресторане'
        verbose_name_plural = 'Информация о ресторане'
    
    def __str__(self):
        return self.name

class Review(models.Model):
    """Отзыв"""
    name = models.CharField('Имя', max_length=100)
    text = models.TextField('Текст отзыва')
    rating = models.IntegerField('Оценка', validators=[MinValueValidator(1), MaxValueValidator(5)])
    is_published = models.BooleanField('Опубликован', default=False)
    created_at = models.DateTimeField('Создано', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
    
    def __str__(self):
        return f"{self.name} - {self.rating}★"