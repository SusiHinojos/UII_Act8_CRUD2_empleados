from django.shortcuts import render, redirect, get_object_or_404
from .models import Empleado # Cambiado de Estudiante a Empleado

# Listar empleados
def inicio(request):
    empleados = Empleado.objects.all() # Cambiado de estudiantes a empleados
    return render(request, 'listar_empleados.html', {'empleados': empleados}) # Cambiado el nombre de la plantilla y la variable de contexto

# Ver empleado (opcional, puedes usarlo si quieres detalle)
def ver_empleado(request, id): # Cambiado de ver_estudiante a ver_empleado
    empleado = get_object_or_404(Empleado, id=id) # Cambiado de Estudiante a Empleado
    return render(request, 'ver_empleado.html', {'empleado': empleado}) # Cambiado el nombre de la plantilla y la variable de contexto

# Agregar empleado
def agregar_empleado(request): # Cambiado de agregar_estudiante a agregar_empleado
    if request.method == 'POST':
        # Asegúrate de que estos nombres de campo coincidan con los 'name' de tus inputs en el formulario agregar_empleado.html
        nombre = request.POST['nombre']
        apellido = request.POST.get('apellido')
        puesto = request.POST['puesto']
        telefono = request.POST.get('telefono', '') # Usar .get() para campos no obligatorios, con un valor por defecto si no se envía
        salario = request.POST['salario'] # Convertir a float o Decimal si es necesario antes de guardar, o el formulario de Django lo maneja si usas uno

        Empleado.objects.create( # Cambiado de Estudiante a Empleado
            nombre=nombre,
            apellido=apellido,
            puesto=puesto,
            telefono=telefono,
            salario=salario
        )
        return redirect('inicio') # Asumiendo que 'inicio' es la URL para listar empleados
    return render(request, 'agregar_empleado.html') # Cambiado el nombre de la plantilla

# Editar empleado
def editar_empleado(request, id): # Cambiado de editar_estudiante a editar_empleado
    empleado = get_object_or_404(Empleado, id=id) # Cambiado de Estudiante a Empleado
    if request.method == 'POST':
        
        empleado.nombre = request.POST['nombre']
        empleado.apellido = request.POST['apellido']
        empleado.puesto = request.POST['puesto']
        empleado.telefono = request.POST.get('telefono', '') 
        empleado.salario = request.POST['salario'] 
        empleado.save()
        return redirect('inicio')
    return render(request, 'editar_empleado.html', {'empleado': empleado})

def borrar_empleado(request, id): 
    empleado = get_object_or_404(Empleado, id=id) 
    if request.method == 'POST':
        empleado.delete()
        return redirect('inicio')
    return render(request, 'borrar_empleado.html', {'empleado': empleado}) 
