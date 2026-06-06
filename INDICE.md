# 📖 Índice del Proyecto - SisReg

## Bienvenida al Sistema de Registro y Gestión de Personas y Negocios

Este documento te guiará a través de todos los recursos disponibles en el proyecto.

---

## 🚀 EMPEZAR AQUÍ

### ⚡ Opción 1: Inicio en 5 minutos
📄 **Archivo**: `backend/INICIO_RAPIDO.md`
- Pasos de instalación rápida
- Comandos esenciales
- Solución de problemas comunes

### 📋 Opción 2: Instrucciones detalladas paso a paso
📄 **Archivo**: `INSTRUCCIONES_EJECUCION.md`
- Cada paso explicado en detalle
- Verificación de instalación
- Comando por comando

### 📚 Opción 3: Documentación completa
📄 **Archivo**: `backend/README.md`
- Descripción completa del proyecto
- Características detalladas
- Configuración avanzada

---

## 📁 ESTRUCTURA DEL PROYECTO

### Entender la arquitectura
📄 **Archivo**: `ESTRUCTURA.md`
- Árbol de carpetas completo
- Descripción de cada archivo
- Relaciones entre módulos

### Verificar lo completado
📄 **Archivo**: `CHECKLIST_COMPLETADO.md`
- Listado de todas las características implementadas
- Estadísticas del código
- Resumen ejecutivo

---

## 🗂️ ESTRUCTURA DE CARPETAS

```
Proyecto de registro/
├── backend/                    # Aplicación Flask
│   ├── app/
│   │   ├── models/            # 4 modelos de BD
│   │   ├── routes/            # 6 blueprints
│   │   ├── templates/         # 18 templates HTML
│   │   └── static/            # CSS y JavaScript
│   ├── config.py              # Configuración
│   ├── run.py                 # Punto de entrada
│   ├── requirements.txt       # Dependencias
│   ├── .env                   # Variables de entorno
│   ├── README.md              # Doc. completa
│   ├── INICIO_RAPIDO.md       # Quick start
│   └── registro.db            # BD (se crea al ejecutar)
│
├── ESTRUCTURA.md              # Descripción técnica
├── INSTRUCCIONES_EJECUCION.md # Paso a paso
├── CHECKLIST_COMPLETADO.md    # Resumen
└── INDICE.md                  # Este archivo
```

---

## 💻 COMANDOS PRINCIPALES

### Instalación inicial (primera vez)
```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Windows
# o: source venv/bin/activate # Linux/Mac
pip install -r requirements.txt
python run.py init-db
python run.py create-admin
```

### Ejecución normal
```bash
cd backend
venv\Scripts\activate          # Windows
python run.py
```

**Acceso**: http://localhost:5000

---

## 📊 CARACTERÍSTICAS IMPLEMENTADAS

### ✅ Autenticación y Seguridad
- [x] Sistema de login/registro
- [x] Contraseñas encriptadas
- [x] Roles (Administrador/Usuario)
- [x] Control de permisos

### ✅ Gestión de Personas
- [x] Registro completo de datos personales
- [x] CRUD (crear, leer, actualizar, eliminar)
- [x] Búsqueda avanzada
- [x] Asociación con negocios

### ✅ Gestión de Negocios
- [x] Registro de establecimientos
- [x] Clasificación por tipo
- [x] Asociación con propietarios
- [x] CRUD completo

### ✅ Galería de Fotografías
- [x] Subida de imágenes
- [x] Clasificación por tipo
- [x] Galerías organizadas
- [x] Eliminación controlada

### ✅ Panel Administrativo
- [x] Gestión de usuarios
- [x] Estadísticas del sistema
- [x] Reportes
- [x] Control de acceso

---

## 🎯 GUÍA RÁPIDA DE TAREAS

### Registrar una persona
1. Ir a "Personas" en el menú
2. Clic en "Registrar Nueva Persona"
3. Completar formulario
4. Guardar

### Registrar un negocio
1. Ir a "Negocios"
2. Clic en "Registrar Nuevo Negocio"
3. Seleccionar propietario (persona)
4. Completar información
5. Guardar

### Subir fotografía
1. Ver una persona o negocio
2. Desplazarse a "Fotografías"
3. Seleccionar archivo
4. Escribir descripción
5. Subir

### Buscar registro
1. Ir a "Personas" → "Buscar"
2. Escribir criterio de búsqueda
3. Seleccionar tipo de búsqueda
4. Ver resultados

### Administrar usuarios (Solo Admin)
1. Ir a "Administración"
2. Clic en "Gestionar Usuarios"
3. Cambiar roles o estado
4. Los cambios se aplican inmediatamente

---

## 🔍 BUSCAR INFORMACIÓN

### ¿Cómo instalo el proyecto?
→ Ver: `INSTRUCCIONES_EJECUCION.md`

### ¿Cuál es la estructura del código?
→ Ver: `ESTRUCTURA.md`

### ¿Qué se implementó?
→ Ver: `CHECKLIST_COMPLETADO.md`

### ¿Cómo registro un usuario?
→ Ver: `backend/README.md` - Sección "Uso"

### ¿Cómo cambio la base de datos?
→ Ver: `backend/README.md` - Sección "Configuración de BD"

### ¿Cómo despliego a producción?
→ Ver: `backend/README.md` - Sección "Consideraciones de Seguridad"

### ¿Qué hacer si algo no funciona?
→ Ver: `INSTRUCCIONES_EJECUCION.md` - Sección "Solución de Problemas"

---

## 📦 TECNOLOGÍAS UTILIZADAS

- **Backend**: Flask 3.0.0
- **ORM**: SQLAlchemy 3.1.1
- **Autenticación**: Flask-Login 0.6.3
- **BD**: SQLite (defecto), PostgreSQL, MySQL
- **Frontend**: Bootstrap 5.3.0
- **Formularios**: WTForms 3.1.1
- **Seguridad**: Werkzeug 3.0.1

---

## 📈 ESTADÍSTICAS DEL PROYECTO

| Aspecto | Cantidad |
|---------|----------|
| Modelos de BD | 4 |
| Blueprints (Rutas) | 6 |
| Templates HTML | 18 |
| Funciones Python | 40+ |
| Funciones JavaScript | 15+ |
| Tablas de BD | 4 |
| Líneas de código Python | 1000+ |
| Líneas de HTML/CSS/JS | 3000+ |

---

## 🔐 ACCESO Y PERMISOS

### Rol: Usuario Regular
- Registrar personas
- Registrar negocios
- Subir fotografías
- Buscar registros propios
- Ver galería personal

### Rol: Administrador
- Todas las funciones de usuario regular
- Gestionar usuarios
- Ver estadísticas globales
- Generar reportes
- Cambiar roles de usuarios

---

## ⚙️ CONFIGURACIÓN

### Base de datos
Editar en `backend/config.py` o `backend/.env`:
```
DATABASE_URL=sqlite:///registro.db
```

### Seguridad
```
SECRET_KEY=tu-clave-secreta
SESSION_COOKIE_SECURE=False  # Cambiar a True en producción
```

### Puertos
En `backend/run.py`:
```python
if __name__ == '__main__':
    app.run(port=5000)  # Cambiar puerto aquí
```

---

## 🐛 OBTENER AYUDA

### Durante la instalación
1. Revisa: `INSTRUCCIONES_EJECUCION.md`
2. Sección: "Solución de Problemas"

### Sobre cómo usar
1. Revisa: `backend/README.md`
2. Sección: "Uso"

### Sobre la arquitectura
1. Revisa: `ESTRUCTURA.md`
2. Busca el módulo específico

### Sobre implementación en producción
1. Revisa: `backend/README.md`
2. Sección: "Consideraciones de Seguridad"

---

## 📞 INFORMACIÓN DE CONTACTO

**Proyecto**: Sistema de Registro y Gestión de Personas y Negocios (SisReg)
**Versión**: 1.0.0
**Estado**: ✅ Completo y Funcional
**Última actualización**: 2024

---

## 🎓 RECURSOS DE APRENDIZAJE

Si deseas aprender más sobre las tecnologías usadas:

- **Flask**: https://flask.palletsprojects.com/
- **SQLAlchemy**: https://www.sqlalchemy.org/
- **Bootstrap**: https://getbootstrap.com/
- **Flask-Login**: https://flask-login.readthedocs.io/

---

## ✅ CHECKLIST ANTES DE INICIAR

- [ ] Python 3.8+ instalado
- [ ] Terminal/PowerShell disponible
- [ ] Carpeta descomprimida correctamente
- [ ] Espacio en disco (200 MB)
- [ ] Conexión a internet (para descargar dependencias)

---

## 🚀 ¿LISTO PARA EMPEZAR?

**Opción 1**: Ejecuta en 5 minutos → `backend/INICIO_RAPIDO.md`

**Opción 2**: Lee todas las instrucciones → `INSTRUCCIONES_EJECUCION.md`

**Opción 3**: Entiende la arquitectura → `ESTRUCTURA.md`

---

**¡Bienvenido a SisReg! Que disfrutes usando el sistema.** 🎉

Para cualquier duda, consulta la documentación o intenta resolver con el archivo de solución de problemas.

---

*Este documento fue generado automáticamente como parte de la implementación del proyecto.*
