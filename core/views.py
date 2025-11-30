from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Producto, Venta

def dashboard_stephy(request):
    # 1. Obtener todos los productos ordenados por nombre
    productos = Producto.objects.all().order_by('nombre')
    
    # 2. Sacamos las categorías directamente del modelo para los botones de filtro
    categorias = Producto.OPCIONES_CATEGORIA
    
    # 3. Filtro: Si Stephy tocó un botón de categoría, filtramos la lista
    categoria_seleccionada = request.GET.get('cat')
    if categoria_seleccionada:
        productos = productos.filter(categoria=categoria_seleccionada)

    # 4. Lógica de Venta (Cuando ella aprieta "Confirmar Venta")
    if request.method == "POST":
        producto_id = request.POST.get('producto_id')
        cantidad = int(request.POST.get('cantidad'))
        
        # Buscamos el producto en la BD
        producto = get_object_or_404(Producto, id=producto_id)
        
        if producto.stock_actual >= cantidad:
            # ¡Venta Exitosa! Creamos el registro
            Venta.objects.create(producto=producto, cantidad=cantidad)
            messages.success(request, f"✅ ¡Vendido! {cantidad} x {producto.nombre}")
        else:
            # Error
            messages.error(request, f"❌ Error: Solo quedan {producto.stock_actual} unidades.")
            
        return redirect('dashboard')

    # Enviamos los datos al HTML
    return render(request, 'core/dashboard.html', {
        'productos': productos,
        'categorias': categorias,
        'cat_actual': categoria_seleccionada
    })