# core/signals.py
import asyncio
import ssl
import aiohttp
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from .models import Reservation

# Отключаем проверку SSL глобально
ssl._create_default_https_context = ssl._create_unverified_context

print(f"🔍 SIGNALS: VK_BOT_TOKEN = {settings.VK_BOT_TOKEN[:20] if settings.VK_BOT_TOKEN else 'None'}...")
print(f"🔍 SIGNALS: ADMIN_VK_ID = {settings.ADMIN_VK_ID}")

if settings.VK_BOT_TOKEN and settings.ADMIN_VK_ID:
    
    @receiver(post_save, sender=Reservation)
    def send_vk_notification(sender, instance, created, **kwargs):
        print(f"🔔 Сигнал сработал! created={created}")
        if not created:
            return
        
        try:
            loop = asyncio.get_event_loop()
        except RuntimeError:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
        
        loop.run_until_complete(_send_vk_message(instance))
    
    async def _send_vk_message(reservation: Reservation):
        """Отправляет сообщение через VK API напрямую"""
        
        # Формируем сообщение
        message = f"""🆕 НОВАЯ БРОНЬ!

👤 Гость: {reservation.guest_name}
📞 Телефон: {reservation.phone}
📅 Дата: {reservation.date}
⏰ Время: {reservation.time}
👥 Гостей: {reservation.guests_count}
📝 Пожелания: {reservation.special_requests or '—'}

Админка: http://127.0.0.1:8000/admin/core/reservation/{reservation.id}/change/"""
        
        # Параметры запроса к VK API
        params = {
            'user_id': settings.ADMIN_VK_ID,
            'message': message,
            'random_id': 0,
            'access_token': settings.VK_BOT_TOKEN,
            'v': '5.131'
        }
        
        # URL для отправки сообщений
        url = 'https://api.vk.com/method/messages.send'
        
        try:
            # Создаём сессию с отключенной проверкой SSL
            connector = aiohttp.TCPConnector(ssl=False)
            async with aiohttp.ClientSession(connector=connector) as session:
                async with session.post(url, data=params) as response:
                    result = await response.json()
                    
                    if 'error' in result:
                        print(f"❌ Ошибка VK API: {result['error']}")
                    else:
                        print(f"✅ Уведомление о брони #{reservation.id} отправлено в ВК")
                        
        except Exception as e:
            print(f"❌ Ошибка отправки: {e}")
else:
    print("⚠️ ВК-бот не настроен: проверьте VK_BOT_TOKEN и ADMIN_VK_ID в .env")