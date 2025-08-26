from django.db import models

# Create your models here.
class Admision(models.Model):
    batchid=models.IntegerField()
    batchtitle=models.CharField(max_length=25)
    startdate = models.DateField(auto_now_add=True)
    batchtime = models.CharField(max_length=45)
    facultyname = models.CharField(max_length=25)
    admisiondate=models.DateField()