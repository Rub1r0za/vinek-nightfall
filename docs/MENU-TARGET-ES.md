# Menús, misiones y settarget

Actualizado el 16 de noviembre de 2026 en Arch Linux, Hyprland 0.57.2 y Rofi 2.1.1.

## Uso

- **Super + D:** aplicaciones con iconos Papirus.
- **Clic en ViNEK / Super + Shift + N:** panel de control con iconos; su primera opción abre las aplicaciones.
- **Super + Shift + M:** misión diaria en español.

```sh
settarget 192.0.2.10 "Laboratorio"
settarget lab.example "Práctica web"
settarget --show
settarget --clear
mission random --daily
mission list --category Redes
```

`settarget` acepta IPv4, IPv6 o nombres de dominio. Guarda una etiqueta local y la muestra en Waybar (hasta dos segundos de demora) y en el siguiente prompt NIGHTFALL. No consulta DNS ni ejecuta herramientas de red. No exporta variables en el shell que lo invoca. Para obtener solamente la dirección: `settarget --address`.

El estado persiste en `${XDG_STATE_HOME:-~/.local/state}/vinek-nightfall/target.json`, con permisos 600 y reemplazo atómico. El panel permite seleccionar y limpiar el objetivo. Los nombres admiten letras, números, espacios, puntos y guiones; no admiten instrucciones de shell ni marcado de colores.

## Corrección de Rofi

El bloque `configuration` anterior escribía varias propiedades con cadenas en una sola línea. En la versión instalada, `-dump-config` reveló que `modes` absorbía `show-icons` y `display-drun`. En la sesión gráfica apareció el error «Failed to execute» con esos fragmentos como comando.

Ahora cada propiedad está en su propia línea, la jerarquía de widgets es explícita y se selecciona Papirus-Dark. Ambos accesos usan `scripts/launcher`. Este conserva stdin/stdout para los submenús y selecciona Wayland cuando está disponible.

Referencia: [documentación oficial de temas Rofi](https://davatorium.github.io/rofi/current/rofi-theme.5/).

## Datos y recuperación

Las 14 misiones originales y la misión de documentación se presentan en español, junto con sus categorías, dificultades, estados y mensajes del greeter. Los identificadores de misiones y el historial permanecen intactos. Antes de traducir una base existente se crea `missions.pre-es.db` junto a `missions.db` mediante la API de backup de SQLite.

La configuración previa a esta corrección está en `backups/menu-fix-before/`. Los respaldos del instalador permanecen en `~/.local/share/vinek-nightfall/backups/20261116T203341Z/`. El desinstalador reconoce el nuevo enlace `~/.local/bin/settarget` y conserva cualquier archivo del usuario que lo haya sustituido. No se modificaron los archivos de bspwm ni sxhkd.

## Validación

- 20 pruebas unitarias, incluidas migración con historial, copia SQLite, persistencia de objetivos, entradas inválidas y regresión del análisis de Rofi.
- ShellCheck, análisis de Zsh y `Hyprland --verify-config`: correctos.
- Menú de aplicaciones y panel abiertos en la sesión Wayland real y comprobados visualmente con sus iconos. Capturas locales en `docs/validation/`, excluidas de Git.
- Módulo Starship y salida JSON de Waybar comprobados con un objetivo de ejemplo en estado temporal; no se dejó un objetivo ficticio activo.
- Instalación, segunda aplicación idempotente y desinstalación probadas en un directorio personal temporal: el comando `settarget` preexistente se recuperó íntegro.

Para repetir las pruebas: `PYTHONPATH=greeter:missions python -m unittest discover -s tests -v`.
