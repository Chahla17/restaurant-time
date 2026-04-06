from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Dish, Reservation, RestaurantInfo, Review, Table, CartItem, Order

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'order')
    list_editable = ('order',)
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_available', 'is_hit', 'is_new', 'image_preview')
    list_editable = ('price', 'is_available', 'is_hit', 'is_new')
    list_filter = ('category', 'is_available', 'is_hit')
    search_fields = ('name',)
    readonly_fields = ('image_preview',)
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 50px; height: 50px; object-fit: cover; border-radius: 8px;" />', obj.image.url)
        return "Нет фото"
    image_preview.short_description = 'Фото'

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('guest_name', 'phone', 'date', 'time', 'guests_count', 'status', 'created_at')
    list_filter = ('status', 'date')
    list_editable = ('status',)
    search_fields = ('guest_name', 'phone', 'email')
    readonly_fields = ('created_at',)

@admin.register(RestaurantInfo)
class RestaurantInfoAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'address', 'phone', 'email', 'work_hours')
        }),
        ('Социальные сети', {
            'fields': ('instagram', 'telegram')
        }),
        ('Визуальное оформление', {
            'fields': ('logo',)
        }),
    )

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'rating', 'is_published', 'created_at')
    list_editable = ('is_published',)
    list_filter = ('rating', 'is_published')

@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ('number', 'capacity', 'hall', 'is_available')
    list_editable = ('is_available',)
    list_filter = ('hall',)

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'session_key', 'dish', 'quantity', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('session_key', 'dish__name')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'customer_name', 'customer_phone', 'total_price', 'order_type', 'status', 'created_at')
    list_filter = ('status', 'order_type', 'payment_method', 'created_at')
    list_editable = ('status',)
    search_fields = ('order_number', 'customer_name', 'customer_phone')
    readonly_fields = ('order_number', 'items_preview', 'created_at')
    
    fieldsets = (
        ('Информация о заказе', {
            'fields': ('order_number', 'status', 'order_type', 'payment_method', 'total_price')
        }),
        ('Клиент', {
            'fields': ('customer_name', 'customer_phone', 'customer_email', 'comment')
        }),
        ('Состав заказа', {
            'fields': ('items_preview',),
            'classes': ('collapse',)
        }),
        ('Доставка', {
            'fields': ('delivery_address', 'entrance', 'floor', 'apartment', 'intercom', 'delivery_time'),
            'classes': ('collapse',)
        }),
        ('Самовывоз', {
            'fields': ('pickup_time',),
            'classes': ('collapse',)
        }),
        ('В зале', {
            'fields': ('hall_date', 'hall_time'),
            'classes': ('collapse',)
        }),
    )
    
    def items_preview(self, obj):
        """Отображение состава заказа в админке"""
        import json
        items = json.loads(obj.items)
        html = '<ul style="margin: 0; padding-left: 20px;">'
        for item in items:
            html += f'<li>{item["name"]} x {item["quantity"]} = {item["total"]} ₽</li>'
        html += '</ul>'
        return format_html(html)
    items_preview.short_description = 'Состав заказа'