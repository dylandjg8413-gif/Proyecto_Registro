# 🎯 Instrucciones de Ejecución - SisReg

## PASO A PASO PARA EJECUTAR EL PROYECTO

### Requisitos
- Python 3.8 o superior
- Windows, Linux o macOS
- Terminal/PowerShell
- ~200 MB de espacio en disco

---

## 1️⃣ PREPARACIÓN INICIAL

### Abrir Terminal en la carpeta del proyecto

**Windows (PowerShell)**:
```powershell
cd "C:\Users\Dylan DJG\Documents\Proyecto de registro\backend"
```

**Linux/Mac**:
```bash
cd ~/Documents/Proyecto\ de\ registro/backend
```

---

## 2️⃣ CREAR ENTORNO VIRTUAL

### Windows
```powershell
python -m venv venv
```

### Linux/Mac
```bash
python3 -m venv venv
```

---

## 3️⃣ ACTIVAR ENTORNO VIRTUAL

### Windows
```powershell
venv\Scripts\activate
```

**Verás que el prompt cambió a**: `(venv) C:\...>`

### Linux/Mac
```bash
source venv/bin/activate
```

**Verás**: `(venv) usuario@equipo:...`

---

## 4️⃣ INSTALAR DEPENDENCIAS

```bash
pip install -r requirements.txt
```

**Esto instalará**:
- Flask y extensiones
- SQLAlchemy (ORM)
- Herramientas de seguridad
- Y más...

---

## 5️⃣ INICIALIZAR BASE DE DATOS

```bash
python run.py init-db
```

**Deberías ver**:
```
Base de datos inicializada.
```

---

## 6️⃣ CREAR USUARIO ADMINISTRADOR

```bash
python run.py create-admin
```

**Se te pedirá ingresar**:
- Nombre de usuario
- Email
- Nombre completo  
- Contraseña

**Ejemplo**:
```
Nombre de usuario: admin
Email: admin@sisreg.com
Nombre completo: Administrador del Sistema
Contraseña: ****
```

---

## 7️⃣ EJECUTAR LA APLICACIÓN

```bash
python run.py
```

**Deberías ver algo como**:
```
* Running on http://127.0.0.1:5000
* Press CTRL+C to quit
```

---

## 8️⃣ ACCEDER A LA APLICACIÓN

**Abre tu navegador y ve a**:
```
http://localhost:5000
```

o

```
http://127.0.0.1:5000
```

---

## 9️⃣ INICIAR SESIÓN

**Usa las credenciales que creaste**:
- Usuario: **(el que ingresaste como nombre de usuario)**
- Contraseña: **(la que ingresaste)**

---

## 🔟 EXPLORAR

Una vez dentro:
1. Explora el Dashboard
2. Registra una nueva persona
3. Crea un negocio
4. Prueba subir una fotografía
5. Si eres admin, accede al panel de administración

---

## ⚙️ COMANDOS ÚTILES

### Ver la aplicación en desarrollo
```bash
python run.py
```

### Cambiar puerto
```bash
python run.py --port 5001
```

### Reinicializar base de datos
```bash
# Primero, detener la aplicación (CTRL+C)
# Luego:
del registro.db  # Windows
rm registro.db   # Linux/Mac

# Reinicializar
python run.py init-db
python run.py create-admin
```

### Entrar en la consola de Python
```bash
# Con variables del proyecto disponibles
python
>>> from app import create_app, db
>>> app = create_app()
```

---

## 🐛 SOLUCIÓN DE PROBLEMAS

### Error: "No se puede encontrar módulo flask"
**Solución**:
```bash
# Asegúrate de que el entorno virtual esté activo
# Windows: (venv) C:\...>
# Linux: (venv) user@...

# Si no lo está, activalo
# Windows: venv\Scripts\activate
# Linux: source venv/bin/activate

# Reinstala dependencias
pip install --upgrade -r requirements.txt
```

### Error: "Puerto 5000 ya en uso"
**Solución**:
```bash
# Opción 1: Usar otro puerto
python run.py --port 5001

# Opción 2: Matar el proceso en el puerto 5000
# Windows (PowerShell como admin):
Get-Process -Id (Get-NetTCPConnection -LocalPort 5000).OwningProcess | Stop-Process -Force

# Linux/Mac:
lsof -ti:5000 | xargs kill -9
```

### Error: "Base de datos bloqueada"
**Solución**:
```bash
# Detener la aplicación (CTRL+C)
# Esperar 10 segundos
# Iniciar de nuevo
```

### Las imágenes no se cargan
**Solución**:
```bash
# Asegúrate de que la carpeta existe
# backend/app/static/uploads/

# Si no existe, crearla o ejecutar
python run.py init-db
```

---

## 📊 VERIFICACIÓN DE INSTALACIÓN

### Verificar que todo esté bien:

```bash
# 1. Verificar Python
python --version

# 2. Verificar pip
pip --version

# 3. Verificar entorno virtual (debe mostrar la ruta)
python -c "import sys; print(sys.prefix)"

# 4. Verificar dependencias
pip list

# 5. Verificar que Flask funciona
python -c "import flask; print(f'Flask {flask.__version__}')"
```

---

## 🔒 SEGURIDAD EN DESARROLLO

- ✅ Las contraseñas están encriptadas
- ✅ Las sesiones son seguras
- ✅ No hay datos reales de ejemplo
- ✅ Se valida toda entrada

**IMPORTANTE**: En producción cambiar:
- `SECRET_KEY` en `.env`
- `SESSION_COOKIE_SECURE = True`
- Usar HTTPS
- Base de datos en servidor

---

## 💾 BACKUPS

### Hacer backup de la base de datos
```bash
# Copiar el archivo
copy registro.db registro_backup_2024.db  # Windows
cp registro.db registro_backup_2024.db    # Linux/Mac
```

### Hacer backup completo del proyecto
```bash
# Comprimir toda la carpeta
tar -czf sisreg_backup.tar.gz backend/  # Linux/Mac
```

---

## 🚀 SIGUIENTE PASO: PRODUCCIÓN

Cuando estés listo para producción:

1. Leer **README.md** - Sección "Implementación en Producción"
2. Configurar PostgreSQL o MySQL
3. Configurar variables de entorno para producción
4. Usar Gunicorn o Waitress como servidor
5. Configurar SSL/TLS
6. Configurar firewall y seguridad

---

## 📞 SOPORTE

Si algo no funciona:

1. **Lee el README.md** completo
2. **Verifica los logs** en la terminal
3. **Comprueba la versión de Python** (debe ser 3.8+)
4. **Intenta reinstalar dependencias**
5. **Contacta al equipo de desarrollo**

---

## ✅ CHECKLIST DE VERIFICACIÓN RÁPIDA

- [ ] Python 3.8+ instalado
- [ ] Entorno virtual creado
- [ ] Dependencias instaladas
- [ ] Base de datos inicializada
- [ ] Usuario admin creado
- [ ] Aplicación corre sin errores
- [ ] Login funciona
- [ ] Dashboard visible
- [ ] Puedo registrar una persona
- [ ] Puedo ver la galería

**¡Si todos los puntos están marcados, estás listo!** ✨

---

**¿Necesitas ayuda?** Consulta la documentación en:
- `README.md` - Documentación completa
- `INICIO_RAPIDO.md` - Guía rápida
- `ESTRUCTURA.md` - Descripción técnica

---

*Generado automáticamente - 2024*
