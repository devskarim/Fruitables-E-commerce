from django.db import models
from django.conf import settings
from django.utils import timezone
from datetime import timedelta

from django.contrib.auth.models import User

class Main(models.Model):
	name = models.CharField(max_length=200)


class Category(models.Model): 
	name = models.CharField(max_length=200)
	is_active = models.BooleanField(default=True)

	def __str__(self):
		return self.name 


class ProductDetail(models.Model):
	name = models.CharField(max_length=200)
	slug = models.SlugField(max_length=200)
	category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='categories')
	price = models.DecimalField(max_digits=5, decimal_places=3)
	description = models.TextField()
	image = models.FileField(upload_to='productImages/') 

	def __str__(self):
		return self.name

class  Review(models.Model): 
	user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
	product = models.ForeignKey(ProductDetail, on_delete=models.CASCADE, related_name='reviews')
	content = models.TextField()
	created_at = models.DateTimeField(auto_now_add=True)


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    telegram_id = models.CharField(max_length=32, unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    avatar = models.FileField(upload_to='avatars/', default='img/avatar.jpg')
    
    def __str__(self):
        return f"{self.user.username} - {self.phone or 'No phone'}"

class TelegramLoginCode(models.Model): 
	telegram_id = models.CharField(max_length=32)
	phone = models.CharField(max_length=20)
	code = models.CharField(max_length=6)
	first_name = models.CharField(max_length=100, blank=True)
	last_name = models.CharField(max_length=100, blank=True)
	created_at = models.DateTimeField(auto_now_add=True)

	def is_expired(self): 
		return timezone.now() > self.created_at + timedelta(minutes=1) 
	
	def __str__(self):
		return f"{self.telegram_id} | {self.code}"