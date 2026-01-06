from django.db import models


class Estudante(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(blank=False, max_length=30)
    cpf = models.CharField(max_length=11)
    data_nascimento = models.DateField()
    celular = models.CharField(max_length=14)

    def __str__(self):
        return self.nome


class Curso(models.Model):
    codigo = models.CharField(max_length=10)
    descricao = models.CharField(max_length=100, blank=False)

    NIVEL = (
        ('B', 'Básico'),
        ('I', 'Intermediário'),
        ('A', 'Avançado'),
    )
    nivel = models.CharField(max_length=1, blank=False, choices=NIVEL, default='B')
    def __str__(self):
        return self.codigo
