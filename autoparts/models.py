from django.db import models


# Create your models here.
class AutoPart(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = "Auto Part"
        verbose_name_plural = "Auto Parts"
        ordering = ('name',)

    def __str__(self):
        return self.name
