from django.db import models
from django.contrib.auth.models import User


class Profil(models.Model):
    owner = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(default='default.jpg', upload_to='profil_pics')
    full_name = models.CharField(blank=True, null=True, max_length=100)
    date_of_birth = models.DateField(blank=True, null=True)
    addres = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20, blank=True)
    bio = models.TextField(blank=True, null=True)
    insurance = models.CharField(blank=True, null=True, max_length=100)


    def __str__(self):
        return f'{self.owner.username} Profil'
    
    
class Tag(models.Model):
    name= models.CharField(max_length=20)    



class LProfil(models.Model):
    owner = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(default='default.jpg', upload_to='lprofil_pics')
    tags= models.ManyToManyField(Tag)
    addres = models.CharField(max_length=100)
    bio = models.TextField(blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True)
    company_name = models.CharField(blank=True, null=True,max_length=100)
    num_stars = models.IntegerField(blank=True, null=True)
    medical_degree = models.CharField(blank=True, null=True,max_length=100)
    available_time = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.owner.username} LProfil'
    

    # Model wizyta
class Wizyta(models.Model):
    STATUS =[('planned','planned'),('canceled','canceled'),('done','done'),('confirmed','confirmed')]
    # Pole author przechowuje informację o autorze postu
    lekarz =models.ForeignKey(LProfil, null=True,on_delete=models.CASCADE)     
    pacjent = models.ForeignKey(Profil, null=True, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    addres = models.CharField(max_length=200)                    
    description = models.TextField(blank=True, null=True)   
    status= models.CharField(max_length=20,choices=STATUS)                  
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    date_of_appointment = models.DateField(null=True, blank=True)
    time_of_appointment = models.TimeField(null=True, blank=True)


    def __str__(self):
        # Metoda __str__ zwraca reprezentację tekstową postu (tytuł + opis)
        return f'{self.title}\n{self.lekarz}\n{self.pacjent}'
    

    
class WizytaPreset(models.Model):
    owner = models.ForeignKey(LProfil, null=True,on_delete=models.CASCADE)       
    title = models.CharField(max_length=200)
    addres = models.CharField(max_length=200)                    
    description = models.TextField(blank=True, null=True)                    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    time_needed = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return f'{self.title}\n{self.description}\n{self.owner}'