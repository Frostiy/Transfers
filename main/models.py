import datetime

from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.db.models import SET_NULL


class Country(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Season(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Club (models.Model):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    coach = models.CharField(max_length=255, blank=True, null=True)
    president = models.CharField(max_length=255, blank=True, null=True)
    found_date = models.DateField(blank=True, null=True)
    country = models.ForeignKey(Country, on_delete=models.SET_NULL, blank=True, null=True)

    def __str__(self):
        return self.name

class Player(models.Model):
    name = models.CharField(max_length=255)
    number = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(99)])
    position = models.CharField(max_length=30)
    price = models.FloatField(validators=[MinValueValidator(0)])
    birthdate = models.DateField(blank=True, null=True)
    club = models.ForeignKey(Club, on_delete=models.SET_NULL, blank=True, null=True)
    country = models.ForeignKey(Country, on_delete=models.SET_NULL, blank=True, null=True)

    def __str__(self):
        return self.name

    @property
    def age (self):
        now_year = datetime.datetime.now().year
        return now_year - self.birthdate.year


class Transfers(models.Model):
    player = models.ForeignKey(Player, on_delete=models.SET_NULL, blank=True, null=True)
    old_club = models.ForeignKey(Club, on_delete=models.SET_NULL, blank=True, null=True, related_name='old_club')
    new_club= models.ForeignKey(Club, on_delete=models.SET_NULL, blank=True, null=True, related_name='new_club')
    price = models.FloatField(validators=[MinValueValidator(0)])
    price_tft = models.FloatField(validators=[MinValueValidator(0)])
    season = models.ForeignKey(Season, on_delete=models.SET_NULL, blank=True, null=True)

    def __str__(self):
        return f"{self.player.name}: {self.old_club} -> {self.new_club}"