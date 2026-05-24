from django.db import models
from django.contrib.auth.models import AbstractUser

#usuario do sistema
class User(AbstractUser):
    role = models.CharField(
    max_length=20,
    choices=[
        ("admin", "Admin"),
        ("professor", "Professor"),
        ("encarregado", "Encarregado"),
        ("aluno", "Aluno"),
    ],
    default="encarregado"
)
    '''ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('professor', 'Professor'),
        ('encarregado', 'Encarregado'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="encarregado")'''
    def save(self, *args, **kwargs):
            if self.is_superuser:
                self.role = "admin"
            super().save(*args, **kwargs)

#Curso
class Curso(models.Model):
    nome=models.CharField(max_length=100, default="Curso Geral")
    def __str__(self):
        return self.nome
        
#Disciplina
class Disciplina(models.Model):
    nome=models.CharField(max_length=100, default="Disciplina")
    curso=models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='disciplina')
    professor = models.ForeignKey(User, on_delete=models.CASCADE, default=1)
    def __str__(self):
        return self.nome

#Aluno
class Aluno(models.Model):
        nome = models.CharField(max_length=100, default="Sem nome")
        encarregado = models.ForeignKey(User, on_delete=models.CASCADE, related_name='alunos')
        curso=models.ForeignKey(Curso, on_delete=models.CASCADE)

        ''' user = models.OneToOneField(User, on_delete=models.CASCADE)
    curso = models.ForeignKey(Curso, on_delete=models.SET_NULL, null=True)
    encarregado = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="alunos")
'''

'''nome = models.CharField(max_length=100, default="Sem nome")
    encarregado = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role':'encarregado'}, related_name='alunos')
    def __str__(self):
        return self.nome'''

#Notas
class Nota(models.Model):
    valor = models.FloatField(default=0)
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE, related_name='notas')
    professor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notas_lancadas')
    disciplina=models.ForeignKey(Disciplina, on_delete=models.CASCADE, related_name='notas', null=True, blank=True)
    #professor = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role':'professor'}, related_name='notas_lancadas')


#Presenças
class Presenca(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE, related_name='presencas')
    presente = models.BooleanField(default=True)
    data = models.DateField(auto_now_add=True)

#Propinas
class Propina(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE, related_name='propinas')
    valor = models.FloatField(default=0)
    mes = models.CharField(max_length=20, default="Janeiro")
    pago = models.BooleanField(default=False)
    data_pagamento = models.DateField(null=True, blank=True)

class Aviso(models.Model):
    TIPO_CHOICES = (
        ('nota', 'Nova Nota'),
        ('reuniao', 'Reunião'),
        ('geral', 'Geral'),
    )
    titulo = models.CharField(max_length=100, default="Sem título")
    mensagem = models.TextField(default="")
    tipo = models.CharField(max_length=20, default="geral")#choices=TIPO_CHOICES

    #prof envia o aviso
    professor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='avisos_enviados')
    #encarregado recebe o aviso
    encarregado = models.ForeignKey(User, on_delete=models.CASCADE, related_name='avisos_recebidos', limit_choices_to={'role':'encarregado'})

    data = models.DateTimeField(auto_now_add=True)

