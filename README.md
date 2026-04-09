# EarthRanger Intelligence Dashboard - SINAPH

Dashboard interactivo para monitoreo de eventos en EarthRanger. Agrupa automáticamente los datos por **4 categorías principales** y proporciona visualización en mapa, gráficos y tabla filtrable.

**Estado:** ✅ Funcional | **Versión:** 1.0 | **Technología:** HTML5 + JavaScript + Python

---

## 🎯 Características

- 📍 **Mapa interactivo** con marcadores de eventos por categoría
- 📊 **Gráficos estadísticos** (pie, barras, línea)
- 🏷️ **4 Categorías de eventos:**
  1. **Monitoreo Biológico** (fauna, flora, monitoreos)
  2. **Monitoreo de Amenazas** (incendios, tala, descombro)
  3. **Monitoreo de Actividades** (patrullajes, información)
  4. **Gestión Técnica de Incidentes** (gestión, incidentes)
- 🔍 **Filtros** por categoría, rango de fechas, estado
- 📋 **Tabla de eventos** con detalles completos
- ⚙️ **Ajustes personalizables** (colores, tamaños, auto-refresh)

---

## 📋 Requisitos

- **Para usar localmente:** Python 3.7+ y navegador moderno
- **Para GitHub Pages:** Token API de EarthRanger
- **Conexión a internet** para acceder a la API de EarthRanger

---

## 🚀 Inicio rápido (Recomendado: Local)

### Paso 1: Obtener token API de EarthRanger

1. Accede a tu instancia de EarthRanger (ej: `https://guardarecursos-sinaph.pamdas.org`)
2. Ve a **Settings → API** (o **Configuración → API**)
3. Copia tu **token de acceso** (o genera uno nuevo)

### Paso 2: Ejecutar proxy local

```powershell
# Windows PowerShell
cd "C:\Users\[tu-usuario]\Downloads\EarthRanger-Intelligence-DashBoard"
python proxy.py
```

Deberías ver:
```
=======================================================
  EarthRanger Dashboard Proxy
=======================================================
  Servidor en:   http://localhost:8765
  Dashboard en:  http://localhost:8765/dashboard
```

### Paso 3: Acceder al dashboard

1. Abre en tu navegador: `http://localhost:8765/dashboard`
2. Completa el formulario:
   - **URL del sitio:** `https://guardarecursos-sinaph.pamdas.org` (o tu instance)
   - **Token de acceso:** [el token que obtuviste]
   - **Días a cargar:** `30` (ajusta según necesites)
3. Haz clic en "**Ingresar al Sistema →**"

✅ ¡Listo! El dashboard cargará los eventos.

---

## 🌐 Desplegar en GitHub Pages

### Opción A: Proxy en máquina local (para desarrolladores)

1. Activa GitHub Pages en tu repositorio:
   - Ve a **Settings → Pages**
   - Selecciona `main` branch, carpeta raíz
2. Abre: `https://tu-usuario.github.io/EarthRanger-Intelligence-DashBoard-SINAPH`
3. **Ejecuta el proxy en tu máquina:**
   ```powershell
   python proxy.py
   ```
4. En el dashboard, en **Ajustes**, ingresa:
   - **URL del proxy remoto:** `http://localhost:8765/proxy?url=`

### Opción B: Proxy remoto en servidor (recomendado para producción)

1. Sube `proxy.py` a un servicio como:
   - [Heroku](https://www.heroku.com) (gratuito con limitaciones)
   - [Railway](https://railway.app)
   - [Render](https://render.com)
2. Obtén la URL del proxy (ej: `https://mi-proxy.herokuapp.com/proxy?url=`)
3. En el dashboard **Ajustes**, ingresa esa URL

---

## 📁 Estructura de archivos

```
.
├── index.html          # Dashboard (interfaz principal)
├── proxy.py            # Proxy Python para evitar CORS
├── README.md           # Este archivo
├── .gitignore          # Archivos a ignorar en git
├── bg_area.jpg         # Imagen de fondo del login
├── logo_er.png         # Logo EarthRanger
├── logo_icf.png        # Logo ICF
└── redirect.html       # Redirección de GitHub Pages (opcional)
```

---

## ⚙️ Configuración del Dashboard

En el dashboard, haz clic en **⚙ Ajustes** para personalizar:

- **Altura de gráficos** — Ajusta el tamaño de las visualizaciones
- **Panel gráficos** — Ancho del panel derecho
- **Sidebar** — Ancho de la barra lateral
- **Auto-refresh** — Minutos entre actualizaciones automáticas
- **Capa de mapa** — Oscuro, Satélite, Topográfico, Calles
- **URL del proxy remoto** — Para GitHub Pages

---

## 🔧 Solución de problemas

### Dashboard carga pero no muestra datos
- ✅ Verifica que el token sea válido
- ✅ Comprueba que la URL sea correcta (sin `/` al final)
- ✅ Revisa la consola del navegador (F12 → Console)

### Error "401 Unauthorized"
- ❌ Token inválido o expirado
- ✅ Obtén uno nuevo en tu instancia de EarthRanger

### Error "CORS" en GitHub Pages
- ❌ Necesitas un proxy remoto o local
- ✅ Sigue la sección **Desplegar en GitHub Pages**

### Proxy no inicia
- ✅ Asegúrate de estar en la carpeta correcta
- ✅ Verifica que Python esté instalado: `python --version`
- ✅ Puerto 8765 no debe estar en uso

---

## 📊 Categorías de eventos

El dashboard agrupa automáticamente los eventos en:

| Categoría | Tipos | Color |
|-----------|-------|-------|
| 🌿 **Monitoreo Biológico** | fauna, flora, colecta, vida silvestre | Verde |
| ⚠️ **Monitoreo de Amenazas** | incendio, tala, quema, descombro | Rojo |
| 📍 **Monitoreo de Actividades** | patrullaje, información, actividades | Amarillo |
| 🛠️ **Gestión Técnica** | gestión, incidentes, técnica | Azul |

---

## 📝 Notas adicionales

- Los datos se cargan desde los últimos **30 días** por defecto (configurable)
- Solo se muestran eventos que tengan coordenadas en el mapa
- Los filtros se aplican en tiempo real sin recargar
- Los ajustes se guardan en localStorage del navegador

---

## 📧 Soporte

Para reportar errores o sugerencias, abre un [Issue](https://github.com/monitoreosinaphicf-del/EarthRanger-Intelligence-DashBoard-SINAPH/issues).

---

**Desarrollado para:** Instituto Nacional de Conservación Forestal (ICF) - SINAPH Honduras  
**Basado en:** EarthRanger API v1.0

