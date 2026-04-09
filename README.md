# EarthRanger Intelligence Dashboard

This folder contains a GitHub-ready package for a static EarthRanger dashboard with optional remote proxy support.

## Files

- `index.html` — dashboard frontend. Contains configuration for EarthRanger API, chart rendering, and remote proxy support.
- `proxy.py` — simple Python proxy script for forwarding API requests if you want to host your own proxy.
- `bg_area.jpg` — dashboard background image.
- `logo_er.png` — EarthRanger logo asset.
- `logo_icf.png` — ICF logo asset.
- `redirect.html` — optional redirect page for GitHub Pages or asset routing.

## How to use

1. Create a new GitHub repository.
2. Upload or push this folder content to the repository root.
3. Enable GitHub Pages on the repository and set the source to the `main` branch root.
4. Open the GitHub Pages URL to access the dashboard.

## Remote proxy setup

- The dashboard includes a `PROXY` configuration field in the settings panel.
- If you host `proxy.py` on a remote server, enter its URL in the dashboard settings.
- The dashboard will use the remote proxy for EarthRanger API requests.

## Local development

To run the proxy locally:

```powershell
cd "C:\Users\cpleites\Downloads\EarthRanger-Intelligence-DashBoard"
python proxy.py
```

Then open `index.html` in a browser or host it from a local web server.
