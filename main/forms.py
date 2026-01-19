from django import forms 
from django.contrib.auth.models import User 
from django.contrib.auth.forms import UserCreationForm

class RegistrationForm(UserCreationForm): 
	first_name = forms.CharField(required=True) 
	email = forms.EmailField(required=True)
	class Meta: 
		model = User 
		fields = ['first_name', 'username', 'email', 'password1', 'password2'] 

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)

		for field in self.fields:
			self.fields[field].help_text = None