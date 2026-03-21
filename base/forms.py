from django.forms import ModelForm

from .models import Room

from django.contrib.auth.models import User



class RoomForm(ModelForm):
    class Meta:
        model= Room
        fields= '__all__' #wszystkie pola z modelu Room, można też podać listę pól, np. fields= ['name', 'description']
        exclude= ['host', 'participants']

class UserForm(ModelForm):
    class Meta:
        model= User
        fields= ['username', 'email']
        

