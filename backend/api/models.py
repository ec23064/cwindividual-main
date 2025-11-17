from django.db import models

# Create your models here.
class Journey(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    is_confirmed = models.BooleanField(default=False)
    budget = models.IntegerField()
    start_date = models.DateField()


class Destination(models.Model):
    journey = models.ForeignKey(Journey, on_delete=models.CASCADE)
    place = models.CharField(max_length=100)
    details = models.TextField()
    is_visited = models.BooleanField(default=False)
    length_of_stay = models.IntegerField()
    arrival_date = models.DateField()