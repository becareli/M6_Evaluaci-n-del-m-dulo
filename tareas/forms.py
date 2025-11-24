# Importamos el módulo de formularios de Django
from django import forms
# Importamos el modelo de Usuario de Django
from django.contrib.auth.models import User
# Para crear usuarios con contraseña encriptada
from django.contrib.auth.forms import UserCreationForm

# Formulario para agregar tareas
class TareaForm(forms.Form):
    # Campo de texto para el título
    # max_length: longitud máxima permitida
    # widget: personaliza cómo se muestra el campo en HTML
    titulo = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'form-control',  # Clase de Bootstrap para estilo
            'placeholder': 'Título de la tarea'  # Texto de ayuda
        })
    )
    
    # Campo de texto largo para la descripción
    # required=False: este campo es opcional
    descripcion = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Descripción de la tarea',
            'rows': 4  # Altura del textarea
        })
    )

# Formulario de registro extendiendo el de Django
class RegistroForm(UserCreationForm):
    # Campo adicional para el email
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'correo@ejemplo.com'
        })
    )
    
    # Metaclase para configurar el formulario
    class Meta:
        model = User  # Modelo asociado
        fields = ('username', 'email', 'password1', 'password2')  # Campos a mostrar
        
    # Personaliza los widgets de los campos heredados
    def __init__(self, *args, **kwargs):
        super(RegistroForm, self).__init__(*args, **kwargs)
        # Añade clases de Bootstrap a cada campo
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Nombre de usuario'
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Contraseña'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirmar contraseña'
        })