# 📘 Documentación del Proyecto - Gestor de Tareas

## 📋 Información General

**Nombre del Proyecto:** Gestor de Tareas  
**Framework:** Django 5.2.7  
**Lenguaje:** Python 3.x  
**Autor:** [Patricio Becar Elissegaray]  
**Fecha:** Octubre 2025  
**Módulo:** M6 - Desarrollo de aplicaciones web con Python y Django  

---

## 🎯 Descripción del Proyecto

El **Gestor de Tareas** es una aplicación web desarrollada con Django que permite a los usuarios gestionar sus tareas personales de forma segura e intuitiva. La aplicación implementa un sistema completo de autenticación y autorización, garantizando que cada usuario solo pueda acceder y gestionar sus propias tareas.

### Características Principales

- ✅ **Sistema de Autenticación Completo**
  - Registro de nuevos usuarios
  - Inicio de sesión seguro
  - Cierre de sesión
  - Protección de vistas con decoradores

- ✅ **Gestión de Tareas (CRUD)**
  - Crear nuevas tareas con título y descripción
  - Ver lista completa de tareas personales
  - Ver detalle individual de cada tarea
  - Eliminar tareas existentes

- ✅ **Interfaz de Usuario Responsiva**
  - Diseño adaptable a diferentes dispositivos
  - Implementado con Bootstrap 5
  - Iconos de Bootstrap Icons
  - Mensajes informativos (feedback al usuario)

- ✅ **Seguridad**
  - Protección CSRF en formularios
  - Validación de datos en el servidor
  - Aislamiento de datos por usuario
  - Configuraciones de producción implementadas

---

## 🏗️ Estructura del Proyecto
```
gestor_tareas_proyecto/
│
├── venv/                                  # Entorno virtual de Python
│   ├── Scripts/                           # Ejecutables (Windows)
│   └── Lib/                               # Bibliotecas instaladas
│
├── gestor_tareas/                         # Carpeta de configuración del proyecto
│   ├── __init__.py                        # Indica que es un paquete Python
│   ├── settings.py                        # Configuración global de Django
│   ├── urls.py                            # URLs principales del proyecto
│   ├── asgi.py                            # Configuración ASGI (despliegue)
│   └── wsgi.py                            # Configuración WSGI (despliegue)
│
├── tareas/                                # Aplicación de gestión de tareas
│   ├── migrations/                        # Migraciones de base de datos
│   │   └── __init__.py
│   │
│   ├── templates/                         # Plantillas HTML
│   │   └── tareas/
│   │       ├── base.html                  # Plantilla base (herencia)
│   │       ├── registro.html              # Formulario de registro
│   │       ├── login.html                 # Formulario de login
│   │       ├── lista_tareas.html          # Lista de tareas
│   │       ├── detalle_tarea.html         # Detalle de una tarea
│   │       └── agregar_tarea.html         # Formulario agregar tarea
│   │
│   ├── __init__.py                        # Indica que es un paquete Python
│   ├── admin.py                           # Configuración del panel admin
│   ├── apps.py                            # Configuración de la aplicación
│   ├── forms.py                           # Formularios personalizados
│   ├── models.py                          # Modelos de datos (no usado)
│   ├── tests.py                           # Pruebas unitarias
│   ├── urls.py                            # URLs de la aplicación
│   └── views.py                           # Vistas (lógica de negocio)
│
├── db.sqlite3                             # Base de datos SQLite (generada)
├── manage.py                              # Script de administración de Django
├── requirements.txt                       # Dependencias del proyecto
├── README.md                              # Información general
└── DOCUMENTACION.md                       # Este archivo
```

---

## 🔧 Arquitectura del Proyecto

### Patrón Arquitectónico: MVC (Modelo-Vista-Controlador)

Django implementa una variación del patrón MVC llamada **MVT (Model-View-Template)**:
```
┌─────────────┐
│   USUARIO   │
└──────┬──────┘
       │ (hace petición HTTP)
       ▼
┌─────────────┐
│    URLS     │ ← urls.py (enrutamiento)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│    VIEWS    │ ← views.py (controlador/lógica)
└──────┬──────┘
       │
       ├──→ forms.py (validación)
       │
       ├──→ TAREAS_MEMORIA (almacenamiento)
       │
       ▼
┌─────────────┐
│  TEMPLATES  │ ← HTML (presentación)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  RESPUESTA  │ → HTML renderizado al usuario
└─────────────┘
```

### Componentes Principales

#### 1. **URLs (`urls.py`)**
Define las rutas de la aplicación:
- `/` → Lista de tareas
- `/registro/` → Registro de usuarios
- `/login/` → Inicio de sesión
- `/logout/` → Cierre de sesión
- `/agregar/` → Agregar tarea
- `/tarea/<id>/` → Detalle de tarea
- `/eliminar/<id>/` → Eliminar tarea

#### 2. **Vistas (`views.py`)**
Contiene la lógica de negocio:
- `registro()` → Crea nuevos usuarios
- `login_view()` → Autentica usuarios
- `logout_view()` → Cierra sesión
- `lista_tareas()` → Muestra todas las tareas del usuario
- `detalle_tarea()` → Muestra una tarea específica
- `agregar_tarea()` → Crea nuevas tareas
- `eliminar_tarea()` → Elimina tareas

#### 3. **Formularios (`forms.py`)**
Define y valida formularios:
- `TareaForm` → Formulario para crear tareas
- `RegistroForm` → Formulario de registro extendido

#### 4. **Templates (HTML)**
Renderiza la interfaz de usuario:
- Herencia de plantillas con `base.html`
- Uso de variables de contexto: `{{ variable }}`
- Estructuras de control: `{% if %}`, `{% for %}`
- Sistema de bloques: `{% block content %}`

---

## 💾 Almacenamiento de Datos

### Tareas en Memoria

**Importante:** Las tareas se almacenan en un **diccionario Python en memoria** según los requisitos del proyecto:
```python
# En views.py
TAREAS_MEMORIA = {}
# Estructura: {username: [{'id': 1, 'titulo': '...', 'descripcion': '...'}, ...]}
```

**Características:**
- ✅ Rápido y simple para desarrollo
- ✅ No requiere configuración de base de datos
- ✅ Cumple con los requisitos de la evaluación
- ❌ Los datos se pierden al reiniciar el servidor
- ❌ No persiste entre sesiones

### Base de Datos SQLite

Solo se usa para:
- ✅ Usuarios registrados (tabla `auth_user`)
- ✅ Sesiones de usuario (tabla `django_session`)
- ✅ Autenticación y permisos

---

## 🚀 Funcionalidades Implementadas

### 1. Sistema de Autenticación

#### Registro de Usuarios
```
Ruta: /registro/
Método: GET, POST
Descripción: Permite crear una cuenta nueva
Validaciones:
- Usuario único
- Email válido
- Contraseña mínimo 8 caracteres
- Confirmación de contraseña
```

**Flujo:**
1. Usuario completa formulario
2. Django valida los datos
3. Se crea el usuario en la base de datos
4. Se inicia sesión automáticamente
5. Redirección a lista de tareas

#### Inicio de Sesión
```
Ruta: /login/
Método: GET, POST
Descripción: Autentica usuarios existentes
Validaciones:
- Usuario y contraseña correctos
```

**Flujo:**
1. Usuario ingresa credenciales
2. Django autentica con `authenticate()`
3. Si es válido, crea sesión con `login()`
4. Redirección a lista de tareas

#### Cierre de Sesión
```
Ruta: /logout/
Método: GET
Descripción: Cierra la sesión del usuario
Protección: Solo usuarios autenticados
```

### 2. Gestión de Tareas

#### Crear Tarea
```
Ruta: /agregar/
Método: GET, POST
Protección: @login_required
Descripción: Crea una nueva tarea

Campos:
- título (obligatorio, max 200 caracteres)
- descripción (opcional)
```

**Flujo:**
1. Usuario completa formulario
2. Django valida los datos
3. Se asigna un ID único
4. Se almacena en `TAREAS_MEMORIA[username]`
5. Mensaje de éxito y redirección

#### Ver Lista de Tareas
```
Ruta: /
Método: GET
Protección: @login_required
Descripción: Muestra todas las tareas del usuario
```

**Características:**
- Diseño en cards responsivo (Bootstrap grid)
- Muestra título y descripción truncada
- Botones de acción (Ver, Eliminar)
- Contador de tareas
- Mensaje cuando no hay tareas

#### Ver Detalle de Tarea
```
Ruta: /tarea/<id>/
Método: GET
Protección: @login_required
Descripción: Muestra información completa de una tarea
```

**Características:**
- ID de la tarea
- Título completo
- Descripción completa
- Botón para eliminar
- Botón para volver a la lista

#### Eliminar Tarea
```
Ruta: /eliminar/<id>/
Método: GET
Protección: @login_required
Descripción: Elimina una tarea permanentemente
```

**Flujo:**
1. Usuario hace clic en "Eliminar"
2. JavaScript muestra confirmación
3. Si acepta, envía petición GET
4. Se busca y elimina de `TAREAS_MEMORIA`
5. Mensaje de confirmación y redirección

---

## 🔒 Seguridad Implementada

### Protección de Vistas
```python
@login_required(login_url='tareas:login')
def lista_tareas(request):
    # Solo usuarios autenticados pueden acceder
    pass
```

**Vistas protegidas:**
- Lista de tareas
- Detalle de tarea
- Agregar tarea
- Eliminar tarea

### Protección CSRF

Todos los formularios incluyen:
```html
{% csrf_token %}
```

Esto previene ataques **Cross-Site Request Forgery**.

### Aislamiento de Datos

Cada usuario solo puede ver y gestionar **sus propias tareas**:
```python
username = request.user.username
tareas = TAREAS_MEMORIA[username]
```

### Validación de Formularios

Django valida automáticamente:
- Tipos de datos correctos
- Longitudes máximas
- Campos requeridos
- Formatos (email, etc.)

### Configuración de Producción
```python
# En settings.py
DEBUG = False                     # Oculta información sensible
ALLOWED_HOSTS = ['tudominio.com'] # Solo hosts autorizados
SECURE_SSL_REDIRECT = True        # Fuerza HTTPS
SESSION_COOKIE_SECURE = True      # Cookies solo por HTTPS
CSRF_COOKIE_SECURE = True         # Token CSRF seguro
X_FRAME_OPTIONS = 'DENY'          # Previene clickjacking
```

---

## 🛠️ Tecnologías Utilizadas

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| **Python** | 3.8+ | Lenguaje de programación |
| **Django** | 5.2.7 | Framework web |
| **SQLite** | 3.x | Base de datos (usuarios) |
| **Bootstrap** | 5.3.0 | Framework CSS |
| **Bootstrap Icons** | 1.10.0 | Iconografía |
| **HTML5** | - | Estructura de páginas |
| **CSS3** | - | Estilos personalizados |
| **JavaScript** | ES6 | Interactividad (confirmaciones) |

---

## 📦 Instalación y Configuración

### Prerrequisitos

- Python 3.8 o superior instalado
- pip (gestor de paquetes de Python)
- Navegador web moderno

### Paso 1: Descargar el Proyecto
```bash
# Si está en GitHub
git clone <url-del-repositorio>
cd gestor_tareas_proyecto

# O simplemente descomprimir el archivo ZIP
```

### Paso 2: Crear Entorno Virtual

El entorno virtual aísla las dependencias del proyecto:
```bash
# En Windows
python -m venv venv

# En Mac/Linux
python3 -m venv venv
```

**¿Qué hace esto?**
- Crea una carpeta `venv/` con una copia de Python
- Permite instalar bibliotecas sin afectar el sistema

### Paso 3: Activar Entorno Virtual
```bash
# Windows (PowerShell)
venv\Scripts\Activate.ps1

# Windows (Command Prompt)
venv\Scripts\activate.bat

# Windows (Git Bash)
source venv/Scripts/activate

# Mac/Linux
source venv/bin/activate
```

**Verificación:** Deberías ver `(venv)` al inicio de tu línea de comandos.

### Paso 4: Instalar Dependencias
```bash
# Instala todas las bibliotecas necesarias
python -m pip install -r requirements.txt
```

**Esto instala:**
- Django 5.2.7
- asgiref (dependencia de Django)
- sqlparse (parser SQL para Django)
- tzdata (zonas horarias)

### Paso 5: Ejecutar Migraciones

Las migraciones crean las tablas en la base de datos:
```bash
python manage.py migrate
```

**¿Qué hace esto?**
- Crea el archivo `db.sqlite3`
- Genera tablas para usuarios, sesiones, permisos, etc.
- No es necesario crear tablas para tareas (están en memoria)

**Salida esperada:**
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  ...
  Applying sessions.0001_initial... OK
```

### Paso 6: (Opcional) Crear Superusuario

Si quieres acceder al panel de administración de Django:
```bash
python manage.py createsuperuser
```

Completa:
- Username: (ej: admin)
- Email: (ej: admin@example.com)
- Password: (mínimo 8 caracteres)

**Panel admin disponible en:** `http://127.0.0.1:8000/admin/`

### Paso 7: Ejecutar Servidor de Desarrollo
```bash
python manage.py runserver
```

**Salida esperada:**
```
Django version 5.2.7, using settings 'gestor_tareas.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### Paso 8: Acceder a la Aplicación

Abre tu navegador en: **http://127.0.0.1:8000/**

---

## 📖 Guía de Uso

### 1. Crear una Cuenta

1. Accede a `http://127.0.0.1:8000/`
2. Haz clic en **"Registrarse"**
3. Completa el formulario:
   - **Usuario:** nombre único (sin espacios)
   - **Email:** correo válido
   - **Contraseña:** mínimo 8 caracteres
   - **Confirmar contraseña:** debe coincidir
4. Haz clic en **"Registrarse"**
5. Serás redirigido automáticamente a tu lista de tareas

### 2. Iniciar Sesión

1. Haz clic en **"Iniciar Sesión"**
2. Ingresa tu **usuario** y **contraseña**
3. Haz clic en **"Entrar"**
4. Accederás a tu dashboard de tareas

### 3. Agregar una Tarea

1. Haz clic en **"Nueva Tarea"** (barra de navegación o botón principal)
2. Completa el formulario:
   - **Título:** Nombre descriptivo (obligatorio)
   - **Descripción:** Detalles adicionales (opcional)
3. Haz clic en **"Guardar Tarea"**
4. Verás un mensaje de éxito y tu tarea en la lista

### 4. Ver Detalles de una Tarea

1. En la lista de tareas, haz clic en **"Ver"**
2. Se mostrará la información completa:
   - ID de la tarea
   - Título completo
   - Descripción completa
3. Puedes eliminarla desde aquí o volver a la lista

### 5. Eliminar una Tarea

1. Haz clic en **"Eliminar"** en la tarjeta de la tarea
2. Confirma la acción en el cuadro de diálogo
3. La tarea se eliminará permanentemente
4. Verás un mensaje de confirmación

### 6. Cerrar Sesión

1. Haz clic en **"Cerrar Sesión"** en la barra de navegación
2. Serás redirigido al login
3. Tus tareas permanecen guardadas (en memoria mientras el servidor esté activo)

---

## 🧪 Pruebas Realizadas

### Checklist de Funcionalidades

- [x] **Registro de usuarios**
  - Usuario único
  - Email válido
  - Contraseña segura
  
- [x] **Inicio de sesión**
  - Credenciales correctas
  - Redirección apropiada
  - Creación de sesión
  
- [x] **Cierre de sesión**
  - Destrucción de sesión
  - Redirección a login
  
- [x] **Crear tareas**
  - Validación de campos
  - Almacenamiento correcto
  - Asignación de ID único
  
- [x] **Ver lista de tareas**
  - Solo tareas del usuario actual
  - Diseño responsivo
  - Manejo de lista vacía
  
- [x] **Ver detalle de tarea**
  - Información completa
  - Protección por usuario
  
- [x] **Eliminar tareas**
  - Confirmación JavaScript
  - Eliminación correcta
  - Mensaje de feedback
  
- [x] **Protección de vistas**
  - Usuarios no autenticados no pueden acceder
  - Redirección a login
  
- [x] **Aislamiento de datos**
  - Usuario A no ve tareas de Usuario B
  - Cada usuario tiene su propio espacio

### Casos de Prueba Ejecutados

#### Test 1: Flujo Completo de Usuario
```
1. Registrar usuario "testuser" ✅
2. Login automático ✅
3. Crear 3 tareas ✅
4. Ver lista (3 tareas visibles) ✅
5. Ver detalle de tarea #1 ✅
6. Eliminar tarea #2 ✅
7. Ver lista (2 tareas restantes) ✅
8. Logout ✅
9. Intentar acceder a / (redirige a login) ✅
```

#### Test 2: Aislamiento de Usuarios
```
1. Crear usuario "user1" con 2 tareas ✅
2. Logout ✅
3. Crear usuario "user2" con 1 tarea ✅
4. Verificar que user2 solo ve 1 tarea ✅
5. Logout ✅
6. Login como "user1" ✅
7. Verificar que user1 ve sus 2 tareas ✅
```

#### Test 3: Validaciones
```
1. Intentar registrar usuario existente ❌ (error mostrado) ✅
2. Contraseñas no coinciden ❌ (error mostrado) ✅
3. Email inválido ❌ (error mostrado) ✅
4. Tarea sin título ❌ (error mostrado) ✅
5. Login con credenciales incorrectas ❌ (error mostrado) ✅
```

---

## ⚠️ Limitaciones Conocidas

### 1. Almacenamiento Volátil

**Problema:** Las tareas se pierden al reiniciar el servidor.

**Motivo:** Almacenamiento en memoria según requisitos del proyecto.

**Solución futura:** Implementar modelo Django para persistir en base de datos.

### 2. No hay Edición de Tareas

**Problema:** No se pueden modificar tareas existentes.

**Motivo:** No especificado en los requisitos.

**Solución futura:** Agregar vista `editar_tarea()` y formulario correspondiente.

### 3. No hay Fecha de Vencimiento

**Problema:** No se puede asignar fecha límite a las tareas.

**Solución futura:** Agregar campo `fecha_vencimiento` al formulario.

### 4. No hay Categorías

**Problema:** No se pueden organizar tareas por categorías.

**Solución futura:** Implementar sistema de etiquetas o categorías.

---

## 🔮 Mejoras Futuras Propuestas

### Corto Plazo
- [ ] Persistencia en base de datos (modelo `Tarea`)
- [ ] Editar tareas existentes
- [ ] Marcar tareas como completadas
- [ ] Ordenar tareas (por fecha, alfabético, etc.)
- [ ] Búsqueda de tareas

### Mediano Plazo
- [ ] Categorías o etiquetas
- [ ] Fechas de vencimiento
- [ ] Prioridades (alta, media, baja)
- [ ] Notificaciones
- [ ] Exportar tareas a PDF/CSV

### Largo Plazo
- [ ] API REST
- [ ] Aplicación móvil
- [ ] Compartir tareas entre usuarios
- [ ] Tareas recurrentes
- [ ] Integración con calendarios

---

## 🐛 Solución de Problemas

### Error: "Session data corrupted"

**Causa:** Cambios en `settings.py` con sesiones activas.

**Solución:**
```bash
python manage.py clearsessions
# o
del db.sqlite3
python manage.py migrate
```

### Error: "No module named 'django'"

**Causa:** Entorno virtual no activado o Django no instalado.

**Solución:**
```bash
# Activar entorno
venv\Scripts\activate

# Instalar dependencias
python -m pip install -r requirements.txt
```

### Error: No se puede ejecutar `python manage.py`

**Causa:** No estás en la carpeta correcta.

**Solución:**
```bash
# Verifica que manage.py esté en la carpeta actual
dir manage.py  # Windows
ls manage.py   # Mac/Linux

# Si no está, navega a la carpeta correcta
cd gestor_tareas_proyecto
```

### Las tareas desaparecieron

**Causa:** Reiniciaste el servidor (almacenamiento en memoria).

**Solución:** Esto es normal según los requisitos. Las tareas persisten solo mientras el servidor está ejecutándose.

### Error 404 en archivos estáticos

**Causa:** Django no encuentra los archivos CSS/JS.

**Solución:**
```bash
# En producción, recolecta archivos estáticos
python manage.py collectstatic
```

---

## 📞 Soporte y Contacto

**Desarrollador:** [Patricio Becar Elissegaray]  
**Email:** [patricio.becar@gmail.com]  
**GitHub:** [becareli]  
**Curso:** Python Full Stack - Skillnest  
**Módulo:** M6 - Django  

Para dudas sobre Django:
- Documentación oficial: https://docs.djangoproject.com/
- Tutorial oficial: https://docs.djangoproject.com/en/5.2/intro/tutorial01/

---

## 📄 Licencia

Este proyecto es de uso educativo, desarrollado como parte del curso Python Full Stack.

---

## 🙏 Agradecimientos

- **Skillnest** por el programa de formación
- **Django Software Foundation** por el framework
- **Bootstrap Team** por el framework CSS
- Comunidad de desarrolladores por recursos y documentación

---

**Última actualización:** Octubre 2025  
**Versión:** 1.0.0  

---

*Documentación generada para la evaluación del Módulo 6 - Desarrollo de aplicaciones web con Python y Django*