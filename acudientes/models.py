from django.db import models


class Acudiente(models.Model):
    id = models.BigAutoField(primary_key=True)
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    tipo_documento = models.CharField(max_length=20, choices=[
        ('CC', 'Cédula de Ciudadanía'),
        ('TI', 'Tarjeta de Identidad'),
        ('CE', 'Cédula de Extranjería'),
        ('PA', 'Pasaporte'),
    ])
    numero_documento = models.CharField(max_length=30, unique=True)
    telefono = models.CharField(max_length=20)
    direccion = models.CharField(max_length=150)
    correo_electronico = models.EmailField(max_length=100, unique=True)
    parentesco = models.CharField(max_length=50)
    fecha_registro = models.DateField(auto_now_add=True)
    fecha_ultima_modificacion = models.DateField(auto_now=True)

    class Meta:
        managed = True
        db_table = 'acudientes'
        verbose_name = 'Acudiente'
        verbose_name_plural = 'Acudientes'

    def __str__(self):
        return f"{self.nombres} {self.apellidos} - {self.numero_documento}"
