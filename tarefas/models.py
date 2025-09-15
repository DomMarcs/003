from django.db import models
from django.utils import timezone

# Create your models here.
class Tarefa(models.Model): 
    titulo = models.CharField(max_length=255)
    descricao = models.TextField(blank=True, null=True)
    data = models.DateField(default=timezone.now)

    def __str__(self):
        return self.titulo