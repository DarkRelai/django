from django.db import models
from django.core.validators import MinValueValidator


class Hudebnik(models.Model):
    jmeno = models.CharField(max_length=100)
    zanr = models.CharField(max_length=50)
    rok_zalozeni = models.PositiveIntegerField()
    popis = models.TextField()

    class Meta:
        ordering = ['jmeno']

    def __str__(self):
        return self.jmeno


class Pisen(models.Model):
    nazev = models.CharField(max_length=100)

    delka = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    rok_vydani = models.PositiveIntegerField()

    hudebnik = models.ForeignKey(
        Hudebnik,
        on_delete=models.CASCADE,
        related_name='pisne'
    )

    class Meta:
        ordering = ['nazev']

    def __str__(self):
        return self.nazev