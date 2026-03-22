from django.db import models
from django.contrib.auth.models import AbstractUser

#usunelismy wszystkie migracje i dodalismy customowego usera, i ponownie migracje z nowa bazą danych
#

class User(AbstractUser):
    name= models.CharField(max_length=200, null=True)
    email= models.EmailField(unique=True, null=True)
    bio= models.TextField(null=True)

    avatar= models.ImageField(null=True, default="avatar.svg")

    USERNAME_FIELD= 'email'
    REQUIRED_FIELDS= []





class Topic(models.Model):
    name= models.CharField(max_length= 200) #nazwa tematu

    def __str__(self):
        return self.name



class Room(models.Model):
    host= models.ForeignKey(User, on_delete= models.SET_NULL, null= True)
    topic= models.ForeignKey(Topic, on_delete= models.SET_NULL, null= True) 
    name= models.CharField(max_length= 200) #nazwa pokoju
    description= models.TextField(null= True, blank= True) #opis pokoju, null=True, bo może być pusty, blank=True, bo może być pusty w formularzu
    participants= models.ManyToManyField(User, related_name= 'participants', blank=True)
    updated= models.DateTimeField(auto_now= True) #data aktualizacji pokoju
    created= models.DateTimeField(auto_now_add= True) #data utworzenia pokoju, auto_now_add, dlatego pola, data jest ustawiana tylko przy tworzeniu obiektu
 

    class Meta:
        ordering= ['-updated', '-created'] #sortowanie pokoi po dacie aktualizacji i utworzenia, - oznacza sortowanie malejące, więc najnowsze pokoje będą na górze listy

    def __str__(self):  #metoda, która zwraca nazwę pokoju, gdy obiekt jest wyświetlany jako string
        return self.name 
    


class Message(models.Model):
    user= models.ForeignKey(User, on_delete= models.CASCADE) #użytkownik, który napisał wiadomość, on_delete=models.CASCADE, bo gdy użytkownik zostanie usunięty, to wiadomości też zostaną usunięte
    room= models.ForeignKey(Room, on_delete= models.CASCADE) #pokój, do którego należy wiadomość, on_delete=models.CASCADE, bo gdy pokój zostanie usunięty, to wiadomości też zostaną usunięte
    body= models.TextField()
    updated= models.DateTimeField(auto_now= True) #data aktualizacji wiadomości
    created= models.DateTimeField(auto_now_add= True) #data utworzenia wiadomo

    class Meta:
        ordering= ['-updated', '-created']
        
    def __str__(self):
        return self.body[0:50] #zwraca pierwsze 50 znaków wiadomości, gdy obiekt jest wyświetlany jako string