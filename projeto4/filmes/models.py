from django.db import models

class Filme(models.Model):
    titulo = models.CharField(max_length=255)
    diretor = models.CharField(max_length=255)
    ano = models.PositiveIntegerField(default=2000)
    genero = models.CharField(max_length=100)
    duracao = models.PositiveIntegerField(default=90)

    def __str__(self):
        return self.titulo