from django.db import models

# Create your models here.
class qr(models.Model):
    titre = models.CharField(max_length=200)
    lien = models.TextField()
    image = models.ImageField(upload_to="qrcodes/", null=True, blank=True)
    date_creat = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = [
            "-date_creat"
        ]
    
    def __str__(self):
        return self.titre