from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
from django.urls import reverse
User = get_user_model()

class Note(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255,verbose_name='Başlık')
    content = models.TextField(blank=True,verbose_name='İçerik')
    created_date = models.DateTimeField(verbose_name="Yayınlama Tarihi", auto_now_add=True)
    completion_date=models.DateTimeField(verbose_name="Bitirme Tarihi",null=True, blank=True)
    image=models.FileField(null=True, blank=True)
    def __str__(self):
        return self.title
    
def get_update_url(self):
    return reverse('update', kwargs={'id': self.id})

def get_delete_url(self):
    return reverse('note_delete', kwargs={'id': self.id})

def get_absolute_url(self):
    return reverse('note_detail', kwargs={'id': self.id})


