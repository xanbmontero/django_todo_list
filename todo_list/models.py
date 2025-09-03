from django.db import models

class List(models.Model):
    item = models.CharField(max_length=200) #(varchar 200)
    completed = models.BooleanField(default=False) #(boolean)

    def __str__(self):
        return self.item