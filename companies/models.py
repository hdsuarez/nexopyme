from django.db import models


class Company(models.Model):

    name = models.CharField(max_length=150)

    tax_id = models.CharField(max_length=30)

    email = models.EmailField()

    phone = models.CharField(max_length=30)

    address = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name