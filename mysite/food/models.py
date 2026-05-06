from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE, null=True)
    food_name = models.CharField(max_length=50)
    food_desc = models.TextField()
    food_price = models.IntegerField()
    food_image = models.CharField(max_length=200, null=True, default='https://simratitaliano.com/img/placeholders/grey_fork_and_knife.png')

    def __str__(self):
        return self.food_name