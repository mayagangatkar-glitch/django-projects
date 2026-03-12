from django.db import models

class Domain(models.Model):
    name = models.CharField(max_length=100, primary_key=True)

    def __str__(self):
        return self.name


class City(models.Model):
    name = models.CharField(max_length=100, primary_key=True)

    def __str__(self):
        return self.name


class Founder(models.Model):
    name = models.CharField(max_length=200, primary_key=True)

    def __str__(self):
        return self.name


class Startup(models.Model):
    # Correct primary key
    id = models.AutoField(primary_key=True)

    name = models.CharField(max_length=200)

    # Foreign keys point to PK of other tables
    domain = models.ForeignKey(Domain, on_delete=models.CASCADE)
    location = models.ForeignKey(City, on_delete=models.CASCADE)

    # A startup can have MANY founders
    founders = models.ManyToManyField(Founder)

    founded_year = models.IntegerField()

    description = models.TextField(blank=True, null=True)
    website = models.URLField(blank=True, null=True)

    registered_address = models.CharField(max_length=200)
    contact_us = models.IntegerField()
    email = models.CharField(max_length=300)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def founders_display(self):
        return ", ".join([f.name for f in self.founders.all()])

    def __str__(self):
        return self.name
