from yookassa import Configuration, Payment
from django.conf import settings

Configuration.account_id = settings.YKASSA_SHOP_ID
Configuration.secret_key = settings.YKASSA_SECRET_KEY

def create_payment(amount, reservation_id, return_url):
    payment = Payment.create({
        "amount": {
            "value": str(amount),
            "currency": "RUB"
        },
        "confirmation": {
            "type": "redirect",
            "return_url": return_url
        },
        "capture": True,
        "description": f"Бронь столика #{reservation_id}",
        "metadata": {
            "reservation_id": reservation_id
        }
    })
    return payment