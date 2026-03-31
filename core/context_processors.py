from django.conf import settings

def farm_settings(request):
    return {
        'FARM_NAME': settings.FARM_NAME,
        'FARM_PHONE': settings.FARM_PHONE,
        'FARM_LOCATION': settings.FARM_LOCATION,
        'FARM_WHATSAPP': settings.FARM_WHATSAPP,
        'FARM_EMAIL': settings.FARM_EMAIL,
    }
