from django.contrib.auth.backends import BaseBackend
from django.contrib.auth.models import User


class TelegramAuthBackend(BaseBackend):
    def authenticate(self, request, telegram_id=None, **kwargs):
        if telegram_id is None:
            return None
        
        try:
            username = f"tg_{telegram_id}"
            user = User.objects.get(username=username)
            return user
        except User.DoesNotExist:
            return None

    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None