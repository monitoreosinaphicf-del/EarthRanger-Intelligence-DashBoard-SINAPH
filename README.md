# EarthRanger Intelligence Dashboard

Este repositorio contiene un dashboard estático para EarthRanger con soporte para proxy remoto o local.

## Archivos

- `index.html` — interfaz principal del dashboard.
- `proxy.py` — proxy Python sencillo para reenviar peticiones a la API de EarthRanger y evitar bloqueos CORS.
- `bg_area.jpg` — imagen de fondo.
- `logo_er.png` — logo de EarthRanger.
- `logo_icf.png` — logo del ICF.
- `redirect.html` — página de redirección útil para GitHub Pages.

## Uso recomendado

1. Crea un repositorio nuevo en GitHub.
2. Empuja este contenido al raíz del repositorio.
3. Activa GitHub Pages en la rama `main` y usa la carpeta raíz.
4. Abre la URL de GitHub Pages para acceder al dashboard.

> Importante: si usas GitHub Pages, es necesario configurar un proxy remoto porque la API de EarthRanger no devuelve cabeceras CORS permitiendo acceso directo desde el navegador.

## Configuración del proxy

- En la pantalla de inicio hay un campo `Proxy remoto`.
- Si ejecutas el proxy localmente, utiliza `http://localhost:8765/proxy?url=`.
- Si hosteas `proxy.py` en otro servidor, ingresa la URL de ese proxy.

## Proxy local

Para ejecutar el proxy en tu máquina local:

```powershell
cd "C:\Users\cpleites\Downloads\EarthRanger-Intelligence-DashBoard"
python proxy.py
```

Luego en el dashboard pon:

- `Proxy remoto`: `http://localhost:8765/proxy?url=`.

## Nota sobre GitHub Pages

Si abres el dashboard desde `https://<usuario>.github.io/...`, debes configurar el proxy antes de ingresar, porque la API de EarthRanger no permite llamadas directas desde ese origen.
