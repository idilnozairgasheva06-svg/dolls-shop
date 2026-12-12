from django.db import models


class Brand(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Doll(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name='dolls')
    model = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    photo = models.ImageField(upload_to='dolls/', blank=True) 

    def __str__(self):
        return f'{self.brand.name} {self.model}'
