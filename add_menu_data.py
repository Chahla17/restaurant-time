import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'restaurant_site.settings')
django.setup()

from core.models import Category, Dish

# Создаем категории
categories = [
    {'name': 'Закуски', 'slug': 'zakuski', 'order': 1},
    {'name': 'Салаты', 'slug': 'salads', 'order': 2},
    {'name': 'Первые блюда', 'slug': 'first', 'order': 3},
    {'name': 'Горячие блюда', 'slug': 'hot', 'order': 4},
    {'name': 'Гриль', 'slug': 'grill', 'order': 5},
    {'name': 'Гарниры', 'slug': 'garnirs', 'order': 6},
    {'name': 'К пиву', 'slug': 'beer', 'order': 7},
    {'name': 'Десерты', 'slug': 'desserts', 'order': 8},
    {'name': 'Хлеб', 'slug': 'bread', 'order': 9},
    {'name': 'Кофе', 'slug': 'coffee', 'order': 10},
    {'name': 'Чай', 'slug': 'tea', 'order': 11},
]

print("Добавляем категории...")
for cat_data in categories:
    cat, created = Category.objects.get_or_create(
        slug=cat_data['slug'],
        defaults={'name': cat_data['name'], 'order': cat_data['order']}
    )
    print(f"{'✅ Создана' if created else 'Уже есть'} категория: {cat.name}")

# Получаем категории
zakuski = Category.objects.get(slug='zakuski')
salads = Category.objects.get(slug='salads')
first = Category.objects.get(slug='first')
hot = Category.objects.get(slug='hot')

# Создаем тестовые блюда
dishes = [
    {'name': 'Цезарь с креветками', 'category': salads, 'description': 'Креветки, пармезан, соус цезарь', 'price': 590, 'weight': 280, 'is_hit': True},
    {'name': 'Стейк Рибай', 'category': hot, 'description': 'Мраморная говядина с овощами гриль', 'price': 1290, 'weight': 300, 'is_hit': True},
    {'name': 'Паста Карбонара', 'category': hot, 'description': 'Спагетти с беконом, пармезаном и яйцом пашот', 'price': 520, 'weight': 280, 'is_new': True},
    {'name': 'Том Ям', 'category': first, 'description': 'Острый тайский суп с креветками', 'price': 650, 'weight': 350, 'is_hit': True},
    {'name': 'Брускетта с томатами', 'category': zakuski, 'description': 'Хрустящий хлеб с томатами и базиликом', 'price': 350, 'weight': 150},
]

print("\nДобавляем блюда...")
for dish_data in dishes:
    dish, created = Dish.objects.get_or_create(
        name=dish_data['name'],
        defaults={
            'category': dish_data['category'],
            'description': dish_data['description'],
            'price': dish_data['price'],
            'weight': dish_data.get('weight', 0),
            'is_hit': dish_data.get('is_hit', False),
            'is_new': dish_data.get('is_new', False),
            'is_available': True,
        }
    )
    print(f"{'✅ Создано' if created else 'Уже есть'} блюдо: {dish.name}")

print(f"\n📊 ИТОГО:")
print(f"   Категорий: {Category.objects.count()}")
print(f"   Блюд: {Dish.objects.count()}")