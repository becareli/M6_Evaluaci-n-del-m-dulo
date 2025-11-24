# 📝 Gestor de Tareas - Django

Aplicación web para gestionar tareas personales desarrollada por Patricio Becar Elissegaray.

## 📋 Descripción

Sistema de gestión de tareas que permite a los usuarios:
- ✅ Registrarse y autenticarse
- ✅ Crear tareas con título y descripción
- ✅ Ver lista de tareas personales
- ✅ Ver detalles de cada tarea
- ✅ Eliminar tareas
- ✅ Interfaz responsiva con Bootstrap 5

**Nota:** Las tareas se almacenan en memoria (no persisten después de reiniciar el servidor).

## 🛠️ Tecnologías Utilizadas

- **Python** 3.8+
- **Django** 4.2+
- **Bootstrap** 5.3
- **SQLite** (para usuarios y autenticación)

## 📁 Estructura del Proyecto
```
gestor_tareas_proyecto/
├── venv/                          # Entorno virtual
├── gestor_tareas/                 # Configuración del proyecto
│   ├── __init__.py
│   ├── settings.py                # Configuración general
│   ├── urls.py                    # URLs principales
│   ├── asgi.py
│   └── wsgi.py
├── tareas/                        # Aplicación de tareas
│   ├── migrations/
│   ├── templates/
│   │   └── tareas/
│   │       ├── base.html          # Plantilla base
│   │       ├── registro.html      # Registro de usuarios
│   │       ├── login.html         # Inicio de sesión
│   │       ├── lista_tareas.html  # Lista de tareas
│   │       ├── detalle_tarea.html # Detalle de tarea
│   │       └── agregar_tarea.html # Agregar tarea
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py                   # Formularios personalizados
│   ├── models.py
│   ├── tests.py
│   ├── urls.py                    # URLs de la app
│   └── views.py                   # Vistas de la app
├── manage.py                      # Gestor de Django
├── requirements.txt               # Dependencias
├── db.sqlite3                     # Base de datos (generada)
└── README.md                      # Este archivo
```

## 🚀 Instalación y Configuración

### 1. Clonar o descargar el proyecto
```bash
# Si usas Git
git clone <url-del-repositorio>
cd gestor_tareas_proyecto

# O simplemente descomprime el archivo ZIP
```

### 2. Crear entorno virtual
```bash
# En Windows
python -m venv venv

# En Mac/Linux
python3 -m venv venv
```

### 3. Activar entorno virtual
```bash
# En Windows (Command Prompt)
venv\Scripts\activate

# En Windows (Git Bash)
source venv/Scripts/activate

# En Mac/Linux
source venv/bin/activate
```

Deberías ver `(venv)` al inicio de tu línea de comandos.

### 4. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 5. Ejecutar migraciones
```bash
python manage.py migrate
```

Este comando crea las tablas necesarias en la base de datos para el sistema de usuarios.

### 6. (Opcional) Crear superusuario
```bash
python manage.py createsuperuser
```

Sigue las instrucciones para crear un usuario administrador. Podrás acceder al panel admin en: `http://127.0.0.1:8000/admin/`

### 7. Ejecutar servidor de desarrollo
```bash
python manage.py runserver
```

La aplicación estará disponible en: **http://127.0.0.1:8000/**

## 📖 Uso de la Aplicación

### Registro de Usuario

1. Accede a la página principal
2. Haz clic en "Registrarse"
3. Completa el formulario con:
   - Nombre de usuario
   - Email
   - Contraseña (mínimo 8 caracteres)
4. Serás redirigido automáticamente a tu lista de tareas

### Iniciar Sesión

1. Haz clic en "Iniciar Sesión"
2. Ingresa tu usuario y contraseña
3. Accede a tu panel de tareas

### Gestionar Tareas

- **Crear tarea:** Clic en "Nueva Tarea" → Completa título y descripción → Guardar
- **Ver detalle:** Clic en botón "Ver" de cualquier tarea
- **Eliminar tarea:** Clic en botón "Eliminar" (requiere confirmación)
- **Cerrar sesión:** Clic en "Cerrar Sesión" en el menú

## ⚙️ Configuración para Producción

### Cambios necesarios en `settings.py`:
```python
# 1. Cambiar DEBUG a False
DEBUG = False

# 2. Configurar ALLOWED_HOSTS
ALLOWED_HOSTS = ['tudominio.com', 'www.tudominio.com']

# 3. Usar una SECRET_KEY segura (generada con variables de entorno)
import os
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY')

# 4. Configurar base de datos de producción (PostgreSQL recomendado)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'nombre_db',
        'USER': 'usuario',
        'PASSWORD': 'contraseña',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Recopilar archivos estáticos:
```bash
python manage.py collectstatic
```

### Servidor WSGI recomendado:

- **Gunicorn** (Linux/Mac)
- **Waitress** (Windows)

## 🧪 Pruebas

### Funcionalidades a probar:

- [x] Registro de nuevos usuarios
- [x] Inicio de sesión
- [x] Cierre de sesión
- [x] Creación de tareas
- [x] Visualización de lista de tareas
- [x] Visualización de detalle de tareas
- [x] Eliminación de tareas
- [x] Protección de vistas (usuarios no autenticados no pueden acceder)
- [x] Aislamiento de tareas por usuario

### Ejecutar pruebas unitarias (si se implementan):
```bash
python manage.py test tareas
```

## 🔒 Seguridad

- Sistema de autenticación de Django
- Protección CSRF en todos los formularios
- Decorador `@login_required` en vistas protegidas
- Validación de formularios
- Contraseñas hasheadas automáticamente
- Mensajes de error genéricos en login

## 📝 Notas Importantes

### Almacenamiento en Memoria

Las tareas se almacenan en un diccionario Python en memoria (`TAREAS_MEMORIA`). Esto significa:

- ✅ Rápido y simple para desarrollo
- ❌ Las tareas se pierden al reiniciar el servidor
- ❌ No es escalable para múltiples servidores

**Para producción:** Implementa modelos de Django para persistir las tareas en la base de datos.

### Mejoras Futuras

- [ ] Persistir tareas en base de datos (crear modelo `Tarea`)
- [ ] Editar tareas existentes
- [ ] Marcar tareas como completadas
- [ ] Fechas de vencimiento
- [ ] Categorías o etiquetas
- [ ] Búsqueda y filtros
- [ ] Ordenamiento personalizado
- [ ] Compartir tareas entre usuarios
- [ ] Notificaciones
- [ ] API REST

## 👨‍💻 Autor

Desarrollado como proyecto del **Módulo 6: Desarrollo de aplicaciones web con Python y Django** del curso Python Full Stack.

## 📄 Licencia

Este proyecto es de uso educativo.

## 📞 Soporte

Para dudas o problemas:
- Email: contacto@skillnest.com
- Revisa la documentación de Django: https://docs.djangoproject.com/

---

**¡Gracias por usar el Gestor de Tareas!** 🎉
```

---

## 🎯 PASO 16: Crear archivo .gitignore

Si vas a usar Git, crea un archivo `.gitignore` para no subir archivos innecesarios:

**Archivo: `.gitignore`**
```
# Entorno virtual
venv/
env/
ENV/

# Base de datos
*.sqlite3
db.sqlite3

# Archivos de Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python

# Django
*.log
local_settings.py
staticfiles/
media/

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~

# Sistema operativo
.DS_Store
Thumbs.db

# Variables de entorno
.env