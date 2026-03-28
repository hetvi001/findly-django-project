from django.db import models
from django.contrib.auth.models import User

# Report Lost Item
class LostItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item_name = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=200)
    date = models.DateField()
    image = models.ImageField(upload_to='lost_items/', blank=True, null=True)

    def __str__(self):
        return self.item_name


# Report Found Item
class FoundItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item_name = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=200)
    date = models.DateField()
    image = models.ImageField(upload_to='found_items/', blank=True, null=True)

    def __str__(self):
        return self.item_name

# Create your models here.
