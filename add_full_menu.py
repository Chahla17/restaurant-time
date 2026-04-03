import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'restaurant_site.settings')
django.setup()

from core.models import Category, Dish

# Сначала удалим старые блюда (если нужно)
Dish.objects.all().delete()
print("🗑️ Старые блюда удалены")

# Создаем категории
categories = {
    'zakuski': Category.objects.get_or_create(name='Закуски', slug='zakuski', order=1)[0],
    'salads': Category.objects.get_or_create(name='Салаты', slug='salads', order=2)[0],
    'first': Category.objects.get_or_create(name='Первые блюда', slug='first', order=3)[0],
    'hot': Category.objects.get_or_create(name='Горячие блюда', slug='hot', order=4)[0],
    'grill': Category.objects.get_or_create(name='Гриль', slug='grill', order=5)[0],
    'garnirs': Category.objects.get_or_create(name='Гарниры', slug='garnirs', order=6)[0],
    'beer': Category.objects.get_or_create(name='К пиву', slug='beer', order=7)[0],
    'desserts': Category.objects.get_or_create(name='Десерты', slug='desserts', order=8)[0],
    'bread': Category.objects.get_or_create(name='Хлеб', slug='bread', order=9)[0],
    'coffee': Category.objects.get_or_create(name='Кофе', slug='coffee', order=10)[0],
    'tea': Category.objects.get_or_create(name='Чай', slug='tea', order=11)[0],
}

print("✅ Категории созданы")

# Закуски
zakuski_data = [
    ('Рыбка в панировке', 'подаётся с соусом тартар', 750, 100, True),
    ('Семга с/с', 'подаётся с лимоном и маслинами на листьях салата', 630, 50, True),
    ('Мясная нарезка', 'язык отварной, шея запечённая, рулет куриный', 750, 150, True),
    ('Сырная тарелка', 'камамбер, бры, дор-блю, маасдам, пармезан с медом, грецким орехом и виноградом', 1000, 150, True),
    ('Телячий язык', 'отварной язык с корнишонами и хреном', 600, 50, True),
    ('Рулетики из баклажанов', 'с сырно-ореховой начинкой', 500, 100, True),
    ('Селедочка с картошечкой', 'картофельные дольки фри, маринованный лучок и зерновая горчица', 500, 100, True),
    ('Оливки/маслины', 'с лимоном и зеленью', 500, 50, True),
    ('Овощная нарезка', 'огурец, помидор, болгарский перец, редис, зелень', 500, 180, True),
    ('Сало "Домашнее"', '', 200, 60, True),
    ('Сыр жареный камамбер и халумис', 'с брусничным джемом и бородинскими гренками', 560, 100, True),
    ('Сыр жареный в беконе', '', 560, 100, True),
    ('Креветки в хрустящей панировке', 'подаются на шпажках с соусом Теряжки или сладкий Чили', 600, 50, True),
    ('Креветки в беконе', 'подаются с соусом Теряжки или сладкий Чили', 600, 100, True),
    ('Сырные шарики', 'соус в ассортименте', 450, 200, True),
]

for name, desc, price, weight, avail in zakuski_data:
    Dish.objects.create(
        name=name,
        category=categories['zakuski'],
        description=desc,
        price=price,
        weight=weight,
        is_available=avail
    )

# Жюльены и горячие закуски
zhulien_data = [
    ('Жюльен грибной', '', 500, 100, True),
    ('Жюльен из языка с грибами', '', 560, 100, True),
    ('Жюльен из курицы с грибами', '', 500, 100, True),
    ('Горячая закуска с креветками', '', 560, 100, True),
    ('Горячая закуска с морским коктейлем', '', 560, 100, True),
]

for name, desc, price, weight, avail in zhulien_data:
    Dish.objects.create(
        name=name,
        category=categories['zakuski'],
        description=desc,
        price=price,
        weight=weight,
        is_available=avail
    )

# Салаты
salads_data = [
    ('TIME с курицей', 'рукола, авокадо, черри, яйцо перепелиное, фирменная заправка', 650, 200, True),
    ('TIME с креветками', 'рукола, авокадо, черри, яйцо перепелиное, фирменная заправка', 700, 250, True),
    ('TIME с сёмгой', 'рукола, авокадо, черри, яйцо перепелиное, фирменная заправка', 780, 300, True),
    ('Цезарь с курицей', 'листья салата, черри, гренки, пармезан, соус "Цезарь"', 530, 200, True),
    ('Цезарь с креветками', 'листья салата, черри, гренки, пармезан, соус "Цезарь"', 630, 250, True),
    ('Цезарь с сёмгой', 'листья салата, черри, гренки, пармезан, соус "Цезарь"', 750, 300, True),
    ('Оливье с языком и курицей', 'на хрустящем тосте', 530, 200, True),
    ('Оливье с сёмгой и красной икрой', '', 650, 200, True),
    ('Греческий', 'листья салата, свежие овощи, сыр фетасса, маслины, оливковое масло', 550, 200, True),
    ('С хрустящими баклажанами', 'черри, творожный сыр, кинза, рукола, кунжут, сладкий соус чили', 530, 220, True),
    ('Нептун', 'кальмары, куриное филе, болгарский перец, сыр, майонез', 690, 200, True),
    ('Под водочку', 'язык, говядина, корнишоны, болгарский перец, грибы, фирменная заправка', 660, 200, True),
    ('Монастырский', 'говядина, свежие овощи, кедровые орешки, майонез', 650, 155, True),
    ('С белой рыбой и креветками', 'тёплый салат. листья салата, черри, сельдерей, красный лук, кунжут', 820, 300, True),
    ('С куриной печенью', 'тёплый салат. листья салата, грибы, кедровые орешки', 680, 250, True),
    ('С говядиной', 'тёплый салат. листья салата, свежие овощи, ореховый соус', 810, 200, True),
    ('Капрезе', 'помидор, моцарелла, рукола, соус песто', 630, 200, True),
]

for name, desc, price, weight, avail in salads_data:
    Dish.objects.create(
        name=name,
        category=categories['salads'],
        description=desc,
        price=price,
        weight=weight,
        is_available=avail
    )

# Первые блюда
first_data = [
    ('Суп "Том Ям"', 'подвёртка с рисом', 650, 350, True),
    ('Солянка мясная', 'подвёртка со сметаной', 420, 350, True),
    ('Борщ с говядиной', 'подвёртка со сметаной, домашним салом и чесночными гренками', 380, 350, True),
    ('Суп из сёмги', '', 450, 350, True),
    ('Бульон с курицей', 'подвёртка с яйцом, зеленью и сухариками', 320, 350, True),
]

for name, desc, price, weight, avail in first_data:
    Dish.objects.create(
        name=name,
        category=categories['first'],
        description=desc,
        price=price,
        weight=weight,
        is_available=avail
    )

# Горячие блюда
hot_data = [
    ('Язык, запеченный с грибами', 'телячий язык под грибным жульеном под сырной шапкой', 750, 100, True),
    ('Пельмени по-домашнему', 'собственного изготовления, подаются со сметаной', 470, 250, True),
    ('Шашлычки из говяжьей печени', 'подаются со сметаной', 540, 140, True),
    ('Сёмга на пару', 'с лимоном и зеленью в кораблике из фольги', 980, 120, True),
    ('Сёмга по-Монастырски', 'запечённая с картофелем, помидорами и грибами под сыром, подаётся в сковородке', 1200, 350, True),
    ('Судак, запечённый под грибным жульеном', '', 900, 120, True),
    ('Сибас запечённый', 'рыбка подаётся целиком со сливочным соусом', 350, 100, True),
    ('Паста с креветками в сливочном соусе', '', 680, 200, True),
    ('Паста с сёмгой в сливочном соусе', '', 800, 200, True),
    ('Паста карбонара в сливочном соусе', '', 640, 200, True),
    ('Паста с курицей в томатном соусе', '', 650, 200, True),
    ('Свинина по-барски', 'сонная отбивная с грибами, под сырной шапкой', 680, 120, True),
    ('Рулет куриный в беконе', 'нежный куриный рулет, начинённый сыром, в беконе', 660, 150, True),
    ('Стейк свиной в сырной корочке', 'стейк в хрустящей панировке из сыра Пармезан с зеленью', 680, 150, True),
]

for name, desc, price, weight, avail in hot_data:
    Dish.objects.create(
        name=name,
        category=categories['hot'],
        description=desc,
        price=price,
        weight=weight,
        is_available=avail
    )

# Гриль
grill_data = [
    ('Стейк из индейки', '', 650, 200, True),
    ('Стейк из курицы', '', 610, 200, True),
    ('Стейк из говядины', '', 1800, 300, True),
    ('Стейк из сёмги', '', 980, 120, True),
    ('Корейка свиная', '', 640, 220, True),
    ('Шея свиная', '', 690, 200, True),
    ('Рёбрышки деликатесные', '', 690, 200, True),
    ('Шашлык из курицы', '', 390, 100, True),
    ('Шашлык из свинины', '', 410, 100, True),
    ('Шашлык из баранины', 'по предварительному заказу', 700, 100, True),
    ('Овощи на гриле', 'цукени, баклажаны, перец болгарский, шампиньоны', 400, 150, True),
]

for name, desc, price, weight, avail in grill_data:
    Dish.objects.create(
        name=name,
        category=categories['grill'],
        description=desc,
        price=price,
        weight=weight,
        is_available=avail
    )

# Гарниры
garnirs_data = [
    ('Картофельные дольки', '', 210, 150, True),
    ('Картофель фри', '', 230, 150, True),
    ('Пюре картофельное', '', 150, 200, True),
    ('Рис золотистый', '', 150, 150, True),
    ('Драники картофельные со сметаной', '', 270, 150, True),
    ('Драники с сёмгой с/с', '', 630, 150, True),
    ('Цветная капуста в сухарях', '', 330, 150, True),
]

for name, desc, price, weight, avail in garnirs_data:
    Dish.objects.create(
        name=name,
        category=categories['garnirs'],
        description=desc,
        price=price,
        weight=weight,
        is_available=avail
    )

# К пиву
beer_data = [
    ('Пивной сэт', 'крылышки, картофель фри, луковые кольца, арахис, фисташки, гренки бородинские, пшеничные, сыр чечил, соус', 1600, 500, True),
    ('Соус Хрен', '', 80, 50, True),
    ('Соус горчица', '', 80, 50, True),
    ('Соус "Цезарь"', '', 80, 50, True),
    ('Соус "Тар-тар"', '', 80, 50, True),
    ('Соус острый', '', 80, 50, True),
    ('Соус сырный', '', 80, 50, True),
    ('Оливковое масло', '', 80, 30, True),
    ('Песто', '', 80, 30, True),
    ('Соус кисло-сладкий', '', 80, 30, True),
]

for name, desc, price, weight, avail in beer_data:
    Dish.objects.create(
        name=name,
        category=categories['beer'],
        description=desc,
        price=price,
        weight=weight,
        is_available=avail
    )

# Десерты
desserts_data = [
    ('Штрудель яблочный', 'подаётся с мороженым', 380, 150, True),
    ('Штрудель грушевый', 'подаётся с мороженым', 380, 150, True),
    ('Штрудель вишневый', 'подаётся с мороженым', 380, 150, True),
    ('Чизкейк', 'в ассортименте', 350, 80, True),
    ('Мороженое ванильное', '', 250, 150, True),
    ('Мороженое клубничное', '', 250, 150, True),
    ('Мороженое шоколадное', '', 250, 150, True),
    ('Фруктовая тарелка', 'сезонные фрукты на выбор', 1000, 1000, True),
    ('Пирожное "Медовик"', '', 360, 150, True),
    ('Пирожное "Красный бархат"', '', 360, 150, True),
    ('Блинчики со сметаной', '', 250, 3, True),
    ('Блинчики со сгущённым молоком', '', 250, 3, True),
    ('Блинчики с мёдом', '', 250, 3, True),
    ('Блинчики с сёмгой', 'слабосолёная семга, сметана', 520, 2, True),
    ('Блинчики с нутеллой', '', 345, 3, True),
    ('Сырники', 'подаются со сметаной и джемом', 250, 3, True),
]

for name, desc, price, weight, avail in desserts_data:
    Dish.objects.create(
        name=name,
        category=categories['desserts'],
        description=desc,
        price=price,
        weight=weight,
        is_available=avail
    )

# Хлеб
bread_data = [
    ('Хлеб черный', '', 35, 75, True),
    ('Хлеб белый', '', 35, 75, True),
    ('Хлеб бородинский', '', 35, 75, True),
    ('Гренки бородинские с чесноком', '', 100, 70, True),
    ('Гренки пшеничные с чесноком', '', 100, 70, True),
    ('Хлебная корзина', '', 200, 0, True),
]

for name, desc, price, weight, avail in bread_data:
    Dish.objects.create(
        name=name,
        category=categories['bread'],
        description=desc,
        price=price,
        weight=weight,
        is_available=avail
    )

# Кофе
coffee_data = [
    ('Эспрессо', '', 150, 30, True),
    ('Эспрессо двойной', '', 230, 60, True),
    ('Американо', '', 150, 200, True),
    ('Флэт уайт', '', 250, 200, True),
    ('Капучино', '', 250, 300, True),
    ('Латте', '', 270, 300, True),
    ('Гляссе', '', 300, 380, True),
    ('Ванильный раф', '', 270, 300, True),
    ('Кофе по-Ирландски', '', 370, 220, True),
]

for name, desc, price, weight, avail in coffee_data:
    Dish.objects.create(
        name=name,
        category=categories['coffee'],
        description=desc,
        price=price,
        weight=weight,
        is_available=avail
    )

# Чай
tea_data = [
    ('Чай чёрный в чашке', '', 60, 0, True),
    ('Чай зелёный в чашке', '', 60, 0, True),
    ('Чай фруктовый в чашке', '', 60, 0, True),
    ('Чёрный чай 1л', '', 320, 0, True),
    ('Зелёный чай 1л', '', 320, 0, True),
    ('Фруктовый чай 1л', '', 320, 0, True),
    ('Облепиховый чай 1л', '', 350, 0, True),
]

for name, desc, price, weight, avail in tea_data:
    Dish.objects.create(
        name=name,
        category=categories['tea'],
        description=desc,
        price=price,
        weight=weight,
        is_available=avail
    )

print("\n✅ МЕНЮ УСПЕШНО ДОБАВЛЕНО!")
print(f"📊 Всего добавлено блюд: {Dish.objects.count()}")
print(f"📂 Категорий: {Category.objects.count()}")