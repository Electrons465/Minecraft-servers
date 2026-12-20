# Mis servidores Minecraft

Panel web para consultar servidores **Minecraft Java** sin tener que mantener encendida la laptop.

## Cómo funciona

- GitHub Actions consulta los servidores cada 10 minutos.
- Se obtiene el estado, jugadores conectados/máximos, versión y latencia cuando el servidor responde.
- GitHub Pages publica el panel web.
- El botón **Actualizar vista** recarga el último resultado publicado; no inicia una consulta nueva al servidor.

## Activación inicial

1. Abre **Settings → Pages** en este repositorio.
2. En **Build and deployment → Source**, selecciona **GitHub Actions**.
3. Abre la pestaña **Actions** y ejecuta **Update Minecraft status and publish dashboard** con **Run workflow**.
4. Espera a que termine correctamente el trabajo.
5. Abre **Settings → Pages** para ver la dirección pública de tu panel.

## Cambiar servidores

Edita `servers.json` y agrega o elimina entradas con este formato:

```json
{"name":"Nombre del servidor","address":"host.example:25565"}
```

Los servidores de esta lista son direcciones públicas. El repositorio es público, por lo que cualquier persona puede verlas.

## Notas

- El panel consulta servidores Minecraft **Java Edition** que respondan al protocolo de estado.
- La consulta es periódica; no es un contador en vivo segundo a segundo.
- GitHub Actions puede retrasar ejecuciones programadas. El intervalo configurado es de 10 minutos, pero no garantiza exactitud al minuto.
- Si un servidor bloquea consultas de estado o usa una configuración especial, puede aparecer como no disponible aunque el servidor esté funcionando.
