from django.contrib import admin
from .models import Category, Dish, Reservation, RestaurantInfo, Review

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'order')
    list_editable = ('order',)
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_available', 'is_hit', 'is_new')
    list_editable = ('price', 'is_available', 'is_hit', 'is_new')
    list_filter = ('category', 'is_available', 'is_hit')
    search_fields = ('name',)

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'date', 'time', 'guests', 'status')
    list_editable = ('status',)
    list_filter = ('status', 'date')
    search_fields = ('name', 'phone')
    readonly_fields = ('created_at',)

@admin.register(RestaurantInfo)
class RestaurantInfoAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Основное', {'fields': ('name', 'address', 'phone', 'email', 'work_hours')}),
        ('Соцсети', {'fields': ('instagram', 'telegram')}),
    )

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'rating', 'is_published', 'created_at')
    list_editable = ('is_published',)
    list_filter = ('rating', 'is_published')