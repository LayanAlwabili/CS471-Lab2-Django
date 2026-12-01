from django.db import models

from django.db import models
# Lab 9 - Publisher Model
class Publisher(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=300)


# Lab 9 - Author Model
class Author(models.Model):
    name = models.CharField(max_length=200)
    DOB = models.DateField(null=True)
# Lab 7 and Lab 9 - Book Model
class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=50)
    price = models.FloatField(default=0.0)
    edition = models.SmallIntegerField(default=1)

    # Lab 9
    quantity = models.IntegerField(default=1)
    pubdate = models.DateTimeField(null=True)
    rating = models.SmallIntegerField(default=1)
    publisher = models.ForeignKey(
        Publisher, null=True, on_delete=models.SET_NULL
    )
    authors = models.ManyToManyField(Author)
# Lab 8 - Task 6: Address Model
class Address(models.Model):
    city = models.CharField(max_length=100)


# Lab 8 - Task 6: Student Model
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    address = models.ForeignKey(Address, on_delete=models.CASCADE)
