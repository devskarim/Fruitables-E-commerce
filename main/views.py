import requests
import logging
import redis

from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView, DetailView
from django.views.generic import TemplateView, CreateView, UpdateView
from django.conf import settings
from django.contrib.auth import logout, login
from django.contrib.auth.models import User
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.backends import ModelBackend
from django.urls import reverse_lazy
from django.shortcuts import redirect

from .forms import RegistrationForm
from .models import Main, ProductDetail, TelegramLoginCode
i = False



logger = logging.getLogger(__name__)

from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import TelegramLoginCode,UserProfile


class SiteLoginView(LoginView):
    template_name = "login.html"

    def post(self, request, *args, **kwargs):
        code = request.POST.get("code")

        if not code:
            return render(request, self.template_name, {
                "error": "Kodni kiriting"
            })

        code = code.strip()

        try:
            obj = TelegramLoginCode.objects.get(code=code)
        except TelegramLoginCode.DoesNotExist:
            return render(request, self.template_name, {
                "error": "Kod topilmadi yoki noto'g'ri"
            })

        if obj.is_expired():
            obj.delete()
            return render(request, self.template_name, {
                "error": "Kod eskirgan. Botdan yangi kod oling"
            })


        user, created = User.objects.get_or_create(
            username=f"tg_{obj.telegram_id}",
            defaults={
                "first_name": obj.first_name,
                "last_name": obj.last_name,
            }
        )

        UserProfile.objects.update_or_create(
            user=user,
            defaults={
                'telegram_id': obj.telegram_id,
                'phone': obj.phone,
            }
        )

        user.backend = 'django.contrib.auth.backends.ModelBackend'
        login(request, user)
        
        obj.delete()

        return redirect("home")
a = 'izzatulloh gey'
class HomeView(ListView):
    template_name  = 'index.html'
    model = ProductDetail
    context_object_name = 'fruit'

class ProfileView(LoginRequiredMixin, DetailView):
    login_url = 'login'
    model = User
    template_name = 'profile.html'
    context_object_name = 'user'
    def get_object(self):
        return self.request.user

    def get_client_ip(self):
        x_forwarded_for = self.request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for: 
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = self.request.META.get('REMOTE_ADDR')
        return ip


    def get_location_from_ip(self, ip):
        try:
            url = f"https://ipapi.co/{ip}/json/"
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                return {
                    "city": data.get("city"),
                    "region": data.get("region"),
                    "country": data.get("country_name"),
                }
        except Exception:
            pass
        return None

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user


        try:
            profile = user.profile
            context['phone'] = profile.phone
            context['telegram_id'] = profile.telegram_id
        except Exception:
            context['phone'] = None
            context['telegram_id'] = None

        ip = self.get_client_ip()
        location = self.get_location_from_ip(ip)
        context['location'] = location

        return context

class EditProfileView(UpdateView):
    template_name = 'profileedit.html'
    context_object_name = 'edits'
    model = User
    fields = ['first_name', 'last_name', 'email']
    success_url = '/profile/'

    def get_object(self):
        return self.request.user
    
    slug_field = "username"
    slug_url_kwarg = "username"


class ShopView(TemplateView):
    template_name = 'shop.html'


class ShopDetailView(DetailView):
	model = ProductDetail
	context_object_name = 'product_details'
	template_name = 'shop-detail.html'


class CartView(TemplateView):
    template_name = 'cart.html'


class CheckoutView(TemplateView):
    template_name = 'chackout.html'


class TestimonialView(TemplateView):
    template_name = 'testimonial.html'
    

class ErrorPageView(TemplateView):
    template_name = "404.html"


class ContactView(View):
    template_name = "contact.html"

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        text = f"""New Message:
					{name} 
					{email}

						📝 {message}
						"""

        url = f"https://api.telegram.org/bot{settings.TELEGRAM_TOKEN}/sendMessage"
        requests.post(url, data={
            "chat_id": settings.TELEGRAM_CHAT_ID,
            "text": text
        })

        return render(request, self.template_name, {
            "success": True
        })