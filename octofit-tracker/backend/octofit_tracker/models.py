from djongo import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    id = models.ObjectIdField(primary_key=True)
    # Zusätzliche Felder für das Benutzerprofil
    bio = models.TextField(blank=True, null=True)
    avatar = models.URLField(blank=True, null=True)

class Team(models.Model):
    id = models.ObjectIdField(primary_key=True)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    members = models.ArrayReferenceField(to=User, on_delete=models.CASCADE)

class Activity(models.Model):
    id = models.ObjectIdField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    activity_type = models.CharField(max_length=50)
    duration = models.IntegerField()  # Minuten
    distance = models.FloatField(blank=True, null=True)  # Kilometer
    date = models.DateTimeField(auto_now_add=True)

class Workout(models.Model):
    id = models.ObjectIdField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    date = models.DateTimeField(auto_now_add=True)

class LeaderboardEntry(models.Model):
    id = models.ObjectIdField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    points = models.IntegerField(default=0)
    rank = models.IntegerField(default=0)

    class Meta:
        ordering = ['rank']
