from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator



class Category(models.Model):
    name = models.CharField(max_length=30)

    def __str__(self):
        return self.name
    

class Company(models.Model):
    name = models.CharField(max_length=30)
    create_at = models.DateField()
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name


class Car(models.Model):
    name = models.CharField(max_length=50)
    company = models.ForeignKey(to=Company, on_delete=models.CASCADE)
    category = models.ForeignKey(to=Category, on_delete=models.CASCADE)
    picture = models.ImageField(upload_to="cars/",null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    model = models.PositiveIntegerField(null=True, blank=True)
    score = models.PositiveIntegerField(validators=[MaxValueValidator(5,0), MinValueValidator(0,0)])

    def __str__(self):
        return f'{self.name} ({self.company})'