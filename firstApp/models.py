from django.db import models

class Data(models.Model):
    data_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date entered")
    def __str__(self):
        return self.data_text + str(self.pub_date)

class Empty(models.Model):
    pass