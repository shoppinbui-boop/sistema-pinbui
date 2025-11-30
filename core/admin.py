from django.contrib import admin
from .models import Producto, Venta

class ProductoAdmin(admin.ModelAdmin):
    list_display = ('sku', 'nombre', 'categoria', 'precio_venta', 'stock_actual')
    list_filter = ('categoria',)
    search_fields = ('nombre', 'sku')

class VentaAdmin(admin.ModelAdmin):
    list_display = ('producto', 'cantidad', 'total_venta', 'fecha')
    list_filter = ('fecha',)

admin.site.register(Producto, ProductoAdmin)
admin.site.register(Venta, VentaAdmin)
