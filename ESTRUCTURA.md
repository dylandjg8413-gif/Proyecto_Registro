# Estructura del Proyecto

```
Proyecto de registro/
│
├── backend/
│   ├── app/
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── usuario.py          # Modelo de usuarios con autenticación
│   │   │   ├── persona.py          # Modelo de personas registradas
│   │   │   ├── negocio.py          # Modelo de negocios
│   │   │   └── fotografia.py       # Modelo de referencias de fotos
│   │   │
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── main.py             # Rutas principales (inicio)
│   │   │   ├── auth.py             # Autenticación y registro
│   │   │   ├── personas.py         # CRUD de personas
│   │   │   ├── negocios.py         # CRUD de negocios
│   │   │   ├── galeria.py          # Gestión de fotografías
│   │   │   └── admin.py            # Panel administrativo
│   │   │
│   │   ├── templates/
│   │   │   ├── base.html           # Plantilla base con navegación
│   │   │   ├── dashboard.html      # Panel principal
│   │   │   │
│   │   │   ├── auth/
│   │   │   │   ├── login.html      # Formulario de login
│   │   │   │   └── registro.html   # Formulario de registro
│   │   │   │
│   │   │   ├── personas/
│   │   │   │   ├── listar.html     # Listado de personas
│   │   │   │   ├── registrar.html  # Formulario de registro
│   │   │   │   ├── ver.html        # Detalles de persona
│   │   │   │   ├── editar.html     # Editar persona
│   │   │   │   ├── buscar.html     # Búsqueda avanzada
│   │   │   │   └── buscar_resultados.html
│   │   │   │
│   │   │   ├── negocios/
│   │   │   │   ├── listar.html     # Listado de negocios
│   │   │   │   ├── registrar.html  # Registro de negocio
│   │   │   │   ├── ver.html        # Detalles de negocio
│   │   │   │   └── editar.html     # Editar negocio
│   │   │   │
│   │   │   ├── galeria/
│   │   │   │   └── galeria.html    # Galería de fotos
│   │   │   │
│   │   │   └── admin/
│   │   │       ├── panel.html      # Panel de administración
│   │   │       ├── usuarios.html   # Gestión de usuarios
│   │   │       ├── estadisticas.html # Estadísticas
│   │   │       └── reportes.html   # Reportes
│   │   │
│   │   ├── static/
│   │   │   ├── css/
│   │   │   │   └── estilos.css     # Estilos personalizados
│   │   │   │
│   │   │   ├── js/
│   │   │   │   └── principal.js    # JavaScript funcional
│   │   │   │
│   │   │   └── uploads/            # Carpeta de fotos cargadas
│   │   │       └── .gitkeep
│   │   │
│   │   ├── database/
│   │   │   └── (scripts de base de datos opcionales)
│   │   │
│   │   └── __init__.py             # Factory function de Flask
│   │
│   ├── config.py                   # Configuración de la aplicación
│   ├── run.py                      # Punto de entrada
│   ├── requirements.txt            # Dependencias Python
│   ├── .env                        # Variables de entorno
│   ├── .gitignore                  # Archivos ignorados
│   ├── README.md                   # Documentación completa
│   └── INICIO_RAPIDO.md            # Guía de inicio rápido
│
└── .git/                           # Control de versiones (opcional)
```

## Descripción de Carpetas

### `/app/models/`
- **usuario.py**: Modelo de Usuario con autenticación por contraseña encriptada
- **persona.py**: Modelo de Personas con datos personales completos
- **negocio.py**: Modelo de Negocios asociados a personas
- **fotografia.py**: Modelo de referencias a fotografías

### `/app/routes/`
- **main.py**: Rutas principales y dashboard
- **auth.py**: Autenticación, login, logout, registro
- **personas.py**: CRUD completo de personas + búsqueda
- **negocios.py**: CRUD de negocios
- **galeria.py**: Gestión de fotografías
- **admin.py**: Panel administrativo y gestión de usuarios

### `/app/templates/`
Organizadas por funcionalidad con jerarquía de carpetas que refleja las rutas

### `/app/static/`
Recursos estáticos: CSS personalizado, JavaScript funcional y carpeta de subidas

## Archivos de Configuración

- **config.py**: Configuraciones por entorno (desarrollo, producción, pruebas)
- **.env**: Variables de entorno (no incluir en git)
- **requirements.txt**: Dependencias Python
- **.gitignore**: Archivos excluidos de git
- **run.py**: Punto de entrada principal

## Base de Datos

Por defecto usa **SQLite** (registro.db), pero se puede cambiar a:
- PostgreSQL
- MySQL
- Cualquier base de datos soportada por SQLAlchemy

## Campos de la Base de Datos

### Tabla: usuarios
- id (PK), nombre_usuario (UNIQUE), email (UNIQUE), password_hash
- nombre_completo, es_administrador, activo
- fecha_creacion, fecha_ultima_sesion

### Tabla: personas
- id (PK), nombre, apellido, numero_identificacion (UNIQUE)
- tipo_identificacion, email, telefono, direccion
- ciudad, departamento, pais, fecha_nacimiento, genero
- observaciones, usuario_id (FK), activo
- fecha_registro, fecha_actualizacion

### Tabla: negocios
- id (PK), nombre, descripcion, tipo_actividad
- direccion, ciudad, departamento, telefono, email
- sitio_web, numero_registro (UNIQUE), persona_id (FK)
- fecha_registro, fecha_actualizacion, observaciones, activo

### Tabla: fotografias
- id (PK), nombre_archivo, ruta_archivo, tipo_fotografia
- descripcion, persona_id (FK), negocio_id (FK)
- fecha_captura, fecha_carga, tamaño_archivo, activo

## Funcionalidades por Módulo

### Autenticación
- Login y registro de usuarios
- Gestión de sesiones
- Control de acceso basado en roles

### Gestión de Personas
- Registro de datos personales
- Edición de información
- Búsqueda avanzada (por nombre, identificación)
- Historial de cambios

### Gestión de Negocios
- Registro asociado a personas
- Clasificación por tipo
- Información comercial completa
- Relación múltiple (una persona puede tener varios negocios)

### Galería
- Subida de fotografías
- Clasificación por tipo
- Búsqueda y filtrado
- Eliminación

### Administración
- Gestión de usuarios
- Cambio de roles
- Activar/desactivar usuarios
- Estadísticas del sistema
- Reportes

---

**Última actualización**: 2024
