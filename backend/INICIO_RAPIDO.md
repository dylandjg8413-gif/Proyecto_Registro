# Guía de Inicio Rápido - SisReg

## ⚡ Inicio Rápido en 5 Minutos

### 1️⃣ Instalación Inicial

```bash
# Clonar o descargar el proyecto
cd Proyecto\ de\ registro/backend

# Crear entorno virtual
python -m venv venv

# Activar entorno (Windows)
venv\Scripts\activate

# O en Linux/Mac
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### 2️⃣ Configuración

```bash
# Editar .env con tu configuración (opcional)
# Las configuraciones por defecto funcionan de inmediato
```

### 3️⃣ Inicializar la Base de Datos

```bash
# Crear tablas
python run.py init-db

# Crear usuario administrador
python run.py create-admin
```

### 4️⃣ Ejecutar la Aplicación

```bash
python run.py
```

La aplicación estará disponible en: **http://localhost:5000**

### 5️⃣ Login

- **Usuario**: El nombre de usuario que registraste como administrador
- **Contraseña**: La contraseña que ingresaste

---

## 📋 Funcionalidades Principales

### Dashboard
- Vista general del sistema
- Acceso rápido a todas las funciones
- Estadísticas personales

### Gestión de Personas
- Registrar nuevas personas
- Editar información
- Buscar por nombre o identificación
- Ver historial de cambios

### Gestión de Negocios
- Registrar negocios asociados a personas
- Clasificación por tipo de actividad
- Información de contacto y ubicación

### Galería de Fotografías
- Subir fotografías desde archivos
- Clasificar por tipo (personas/negocios)
- Búsqueda y filtrado
- Eliminar fotografías

### Panel Administrativo (Solo Admin)
- Gestionar usuarios
- Ver estadísticas del sistema
- Generar reportes
- Controlar acceso

---

## 🔧 Solución de Problemas

### Error: "No se puede conectar a la base de datos"
```bash
# Eliminar la base de datos anterior
rm registro.db  # en Linux/Mac
del registro.db  # en Windows

# Reinicializar
python run.py init-db
```

### Error: "Puerto 5000 ya está en uso"
```bash
# Usar otro puerto
python run.py --port 5001
```

### Error: "Módulo no encontrado"
```bash
# Asegurarte de que el entorno virtual está activado
venv\Scripts\activate  # Windows

# Reinstalar dependencias
pip install --upgrade -r requirements.txt
```

---

## 📚 Estructura de Carpetas

```
backend/
├── app/
│   ├── models/           # Modelos de base de datos
│   ├── routes/           # Rutas y lógica
│   ├── templates/        # Plantillas HTML
│   ├── static/           # CSS, JS, imágenes
│   │   ├── css/
│   │   ├── js/
│   │   └── uploads/      # Fotografías cargadas
│   └── __init__.py
├── config.py             # Configuración
├── run.py                # Punto de entrada
├── requirements.txt      # Dependencias
├── .env                  # Variables de entorno
└── README.md             # Documentación completa
```

---

## 🎯 Próximos Pasos

1. **Crear tu primer usuario** (ya lo hiciste)
2. **Explorar el Dashboard** para familiarizarte
3. **Registrar una persona** con información de prueba
4. **Crear un negocio** asociado
5. **Subir una fotografía** para probar la galería
6. **Acceder al panel de administración** (si eres admin)

---

## 💡 Tips Útiles

- **Búsqueda**: Utiliza la función de búsqueda avanzada para encontrar personas rápidamente
- **Filtros**: En la galería puedes filtrar por tipo de fotografía
- **Reportes**: Los administradores pueden generar reportes del sistema
- **Seguridad**: Los administradores pueden gestionar qué usuarios tienen acceso al sistema

---

## 📞 Soporte

Si encuentras problemas:

1. Verifica el archivo `run.py` para comandos útiles
2. Consulta el `README.md` para documentación completa
3. Revisa los logs en la terminal para errores específicos

---

## 🚀 Implementación en Producción

**IMPORTANTE**: Antes de llevar a producción:

1. Cambiar `SECRET_KEY` en `.env`
2. Configurar `DATABASE_URL` con PostgreSQL o MySQL
3. Configurar `SESSION_COOKIE_SECURE = True`
4. Usar HTTPS
5. Configurar variables de entorno correctas
6. Hacer backup de la base de datos

---

**¡Listo! Ahora puedes comenzar a usar SisReg.**
