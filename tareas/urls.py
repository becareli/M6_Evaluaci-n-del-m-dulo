# Importamos path para definir rutas URL
from django.urls import path
# Importamos las vistas que crearemos más adelante
from . import views

# app_name nos ayuda a referenciar estas URLs en las plantillas
app_name = 'tareas'

# Lista de patrones de URL
urlpatterns = [
    # Ruta principal: lista de tareas
    path('', views.lista_tareas, name='lista_tareas'),
    
    # Ruta para ver detalle de una tarea específica
    # <int:tarea_id> captura un número entero de la URL
    path('tarea/<int:tarea_id>/', views.detalle_tarea, name='detalle_tarea'),
    
    # Ruta para agregar nueva tarea
    path('agregar/', views.agregar_tarea, name='agregar_tarea'),
    
    # Ruta para eliminar una tarea
    path('eliminar/<int:tarea_id>/', views.eliminar_tarea, name='eliminar_tarea'),
    
    # Rutas de autenticación
    path('registro/', views.registro, name='registro'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]