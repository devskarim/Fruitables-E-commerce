from django.urls import path 

from .views import HomeView, SiteLoginView, ProfileView, ShopView, ShopDetailView, CartView, CheckoutView, TestimonialView, ContactView, ErrorPageView, EditProfileView


urlpatterns = [
	path('login/', SiteLoginView.as_view(), name='login'),
	path('login/', SiteLoginView.as_view(), name='logout'),
	path('edit-profile/<slug:username>', EditProfileView.as_view(), name="edit"),
	path("", HomeView.as_view(), name='home'),
	path('profile/', ProfileView.as_view(), name='profile'),
	path('shop/', ShopView.as_view(), name='shop'),
	path('shop-detail/<slug:slug>/', ShopDetailView.as_view(), name='product_detail'),
	path('cart/', CartView.as_view(), name='cart'),
	path('checkout/', CheckoutView.as_view(), name='checkout'),
	path('testimonial/', TestimonialView.as_view(), name='testimonial'),
	path('contact/', ContactView.as_view(), name='contact'),
	path('404_page/', ErrorPageView.as_view(), name="error_404")
]