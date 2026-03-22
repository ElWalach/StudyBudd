from django.forms import ModelForm

from .models import Room, User

from django.contrib.auth.forms import UserCreationForm

class MyUserCreationForm(UserCreationForm):
    class Meta:
        model= User
        fields= ['name', 'username', 'email', 'password1', 'password2']

class RoomForm(ModelForm):
    class Meta:
        model= Room
        fields= '__all__' #wszystkie pola z modelu Room, można też podać listę pól, np. fields= ['name', 'description']
        exclude= ['host', 'participants']

class UserForm(ModelForm):
    class Meta:
        model= User
        fields= ['avatar','name','username', 'email', 'bio']
        

