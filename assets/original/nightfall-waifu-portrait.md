# NIGHTFALL — wallpaper vertical

Ilustración original generada con la herramienta integrada `image_gen` mediante la habilidad imagegen. Archivo: `nightfall-waifu-portrait.png`. Destino: HDMI-A-1, orientación lógica vertical 768 × 1024. Se conserva el wallpaper principal de DP-2.

El ajuste por monitor se conserva en `~/.local/state/vinek-nightfall/desktop.json`; `session-start` vuelve a cargarlo al iniciar Hyprland. No se modifican posiciones, resoluciones ni rotación de monitores.

Aplicar de nuevo desde la sesión Hyprland:

```sh
python ~/vinek-nightfall/scripts/nightfall.py wallpaper ~/vinek-nightfall/assets/original/nightfall-waifu-portrait.png --output HDMI-A-1
```

Volver a la imagen anterior en el vertical:

```sh
python ~/vinek-nightfall/scripts/nightfall.py wallpaper ~/vinek-nightfall/assets/original/nightfall-anime.png --output HDMI-A-1
```

## Prompt final

Use case: stylized-concept. Asset type: finished portrait desktop wallpaper for a 768x1024 vertical monitor; portrait 3:4 aspect ratio, ideally 1536x2048. Create a beautiful ORIGINAL adult anime woman, visibly mid twenties, with long flowing dark violet hair with lavender highlights, expressive lavender eyes, subtle confident warm smile, sleek black high-collar cyberpunk jacket with small cyan illuminated seams and a single delicate violet hair accessory. Elegant three-quarter length portrait, looking toward viewer, relaxed pose, hands naturally in jacket pockets, no weapons. Nighttime Japanese cyberpunk city rooftop, distant blurred violet urban lights, faint rain atmosphere, luminous crescent moon, subtle cyan rim lighting. Professional high-end Japanese anime key visual illustration, finely drawn face and hair, painterly cel shading, atmospheric depth, tasteful polished detail. NIGHTFALL palette: 75% deep black-purple #0A0911 and #181424, 20% electric violet #A855F7 and lilac #C4B5FD, 5% cyan #4DE3E6 highlights, foreground pale #F1EAFF. Keep image dark and restful as a desktop wallpaper, not oversaturated neon. Portrait upright orientation; head centered in upper third with ample headroom, full hair inside frame, body extends down center, generous safe margins for monitor crop. No typography, no logos, no watermark, no UI, no border, no other characters. Nonsexual fully clothed adult character.
