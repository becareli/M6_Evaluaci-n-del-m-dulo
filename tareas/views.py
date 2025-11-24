# Importaciones necesarias
from django.shortcuts import render, redirect  # render: mostrar plantilla, redirect: redirigir
from django.contrib.auth import login, logout, authenticate  # Funciones de autenticación
from django.contrib.auth.decorators import login_required  # Decorador para proteger vistas
from django.contrib import messages  # Para mensajes flash
from .forms import TareaForm, RegistroForm  # Nuestros formularios personalizados

# Diccionario global para almacenar tareas en memoria
# Estructura: {username: [{'id': 1, 'titulo': '...', 'descripcion': '...'}, ...]}
TAREAS_MEMORIA = {}

# Contador global para asignar IDs únicos a las tareas
CONTADOR_ID = 1

# ==================== VISTAS DE AUTENTICACIÓN ====================

def registro(request):
    """
    Vista para registrar nuevos usuarios
    """
    # Si el usuario ya está autenticado, redirigir a la lista
    if request.user.is_authenticated:
        return redirect('tareas:lista_tareas')
    
    # Si es una petición POST (envío del formulario)
    if request.method == 'POST':
        # Crea el formulario con los datos enviados
        form = RegistroForm(request.POST)
        
        # Valida los datos del formulario
        if form.is_valid():
            # Guarda el nuevo usuario en la base de datos
            user = form.save()
            # Inicializa la lista de tareas del usuario en memoria
            TAREAS_MEMORIA[user.username] = []
            # Autentica y loguea automáticamente al usuario
            login(request, user)
            # Mensaje de éxito
            messages.success(request, '¡Registro exitoso! Bienvenido.')
            # Redirige a la lista de tareas
            return redirect('tareas:lista_tareas')
    else:
        # Si es GET, muestra el formulario vacío
        form = RegistroForm()
    
    # Renderiza la plantilla con el formulario
    return render(request, 'tareas/registro.html', {'form': form})


def login_view(request):
    """
    Vista para iniciar sesión
    """
    # Si ya está autenticado, redirigir
    if request.user.is_authenticated:
        return redirect('tareas:lista_tareas')
    
    if request.method == 'POST':
        # Obtiene los datos del formulario
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Intenta autenticar al usuario
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # Si las credenciales son correctas
            login(request, user)
            # Si el usuario no tiene tareas en memoria, inicializar
            if user.username not in TAREAS_MEMORIA:
                TAREAS_MEMORIA[user.username] = []
            messages.success(request, f'¡Bienvenido de nuevo, {user.username}!')
            return redirect('tareas:lista_tareas')
        else:
            # Si las credenciales son incorrectas
            messages.error(request, 'Usuario o contraseña incorrectos.')
    
    return render(request, 'tareas/login.html')


def logout_view(request):
    """
    Vista para cerrar sesión
    """
    logout(request)  # Cierra la sesión del usuario
    messages.info(request, 'Has cerrado sesión correctamente.')
    return redirect('tareas:login')


# ==================== VISTAS DE TAREAS ====================

@login_required(login_url='tareas:login')  # Requiere autenticación
def lista_tareas(request):
    """
    Vista para mostrar todas las tareas del usuario autenticado
    """
    # Obtiene el nombre del usuario actual
    username = request.user.username
    
    # Si el usuario no tiene tareas en memoria, inicializar lista vacía
    if username not in TAREAS_MEMORIA:
        TAREAS_MEMORIA[username] = []
    
    # Obtiene las tareas del usuario
    tareas = TAREAS_MEMORIA[username]
    
    # Renderiza la plantilla con las tareas
    return render(request, 'tareas/lista_tareas.html', {'tareas': tareas})


@login_required(login_url='tareas:login')
def detalle_tarea(request, tarea_id):
    """
    Vista para mostrar el detalle de una tarea específica
    tarea_id: ID de la tarea capturado desde la URL
    """
    username = request.user.username
    
    # Busca la tarea con el ID especificado
    tarea = None
    for t in TAREAS_MEMORIA.get(username, []):
        if t['id'] == tarea_id:
            tarea = t
            break
    
    # Si no se encuentra la tarea
    if tarea is None:
        messages.error(request, 'Tarea no encontrada.')
        return redirect('tareas:lista_tareas')
    
    return render(request, 'tareas/detalle_tarea.html', {'tarea': tarea})


@login_required(login_url='tareas:login')
def agregar_tarea(request):
    """
    Vista para agregar una nueva tarea
    """
    global CONTADOR_ID  # Permite modificar la variable global
    
    if request.method == 'POST':
        # Crea el formulario con los datos enviados
        form = TareaForm(request.POST)
        
        if form.is_valid():
            # Obtiene los datos limpios del formulario
            titulo = form.cleaned_data['titulo']
            descripcion = form.cleaned_data['descripcion']
            username = request.user.username
            
            # Crea la nueva tarea
            nueva_tarea = {
                'id': CONTADOR_ID,  # ID único
                'titulo': titulo,
                'descripcion': descripcion
            }
            
            # Añade la tarea a la lista del usuario
            if username not in TAREAS_MEMORIA:
                TAREAS_MEMORIA[username] = []
            
            TAREAS_MEMORIA[username].append(nueva_tarea)
            CONTADOR_ID += 1  # Incrementa el contador
            
            messages.success(request, 'Tarea agregada exitosamente.')
            return redirect('tareas:lista_tareas')
    else:
        # Muestra el formulario vacío
        form = TareaForm()
    
    return render(request, 'tareas/agregar_tarea.html', {'form': form})


@login_required(login_url='tareas:login')
def eliminar_tarea(request, tarea_id):
    """
    Vista para eliminar una tarea
    """
    username = request.user.username
    
    # Busca y elimina la tarea
    tareas = TAREAS_MEMORIA.get(username, [])
    tarea_eliminada = False
    
    for i, tarea in enumerate(tareas):
        if tarea['id'] == tarea_id:
            # Elimina la tarea de la lista
            tareas.pop(i)
            tarea_eliminada = True
            break
    
    if tarea_eliminada:
        messages.success(request, 'Tarea eliminada correctamente.')
    else:
        messages.error(request, 'Tarea no encontrada.')
    
    return redirect('tareas:lista_tareas')
