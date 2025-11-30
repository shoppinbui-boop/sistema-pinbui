from django.db import models
from django.utils import timezone

class Categoria(models.Model):
    nombre = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    # Categorías personalizadas de Pinbui Shop
    OPCIONES_CATEGORIA = [
        ('squishies', 'Squishies y Anti-estrés'),
        ('carteras', 'Carteras'),
        ('bolsos', 'Bolsos'),
        ('mochilas', 'Mochilas'),
        ('agendas', 'Agendas y Papelería'),
        ('peluches', 'Peluches'),
        ('otros', 'Otros'),
    ]

    sku = models.CharField(max_length=50, unique=True, verbose_name="Código (SKU)")
    nombre = models.CharField(max_length=100)
    # Usamos choices para que sea una lista desplegable fácil
    categoria = models.CharField(max_length=20, choices=OPCIONES_CATEGORIA, default='otros') 
    
    precio_costo = models.IntegerField(default=0, help_text="Costo de compra")
    precio_venta = models.IntegerField(default=0, help_text="Precio al público")
    stock_actual = models.IntegerField(default=0)
    
    def __str__(self):
        return f"{self.nombre} (Stock: {self.stock_actual})"

class Venta(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField()
    fecha = models.DateTimeField(default=timezone.now)
    total_venta = models.IntegerField(editable=False)

    def save(self, *args, **kwargs):
        # Calculamos el total y descontamos stock automáticamente
        self.total_venta = self.producto.precio_venta * self.cantidad
        self.producto.stock_actual -= self.cantidad
        self.producto.save()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Venta: {self.cantidad} x {self.producto.nombre}"
