from django.db import models


class ToDo(models.Model):
    CHOICES = [
            ('N', 'Norm'),
            ('M', 'Important'),
            ('V', 'Very Important'),
        ]
    title = models.CharField(max_length=255)
    description = models.TextField()
    start_data = models.DateTimeField(auto_now_add=True)
    finish_data = models.DateTimeField(auto_now_add=False, null=True, blank=True)
    image = models.ImageField(upload_to='product_images/')
    choise = models.CharField(max_length=1, choices=CHOICES, default='N')


    def __str__(self):
        return self.title


