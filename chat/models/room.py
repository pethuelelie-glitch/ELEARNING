from django.db import models
from base.models.standard_model import StandardModel

class Room(StandardModel):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)