# core/context_processors.py
from .models import RestaurantInfo

def restaurant_info(request):
    """
    Добавляет информацию о ресторане во все шаблоны
    """
    try:
        info = RestaurantInfo.objects.first()
    except:
        info = None
    
    return {'restaurant_info': info}