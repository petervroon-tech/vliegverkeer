# 🏗️ Technische Architectuur — Vliegverkeer

Dit document beschrijft de technische opbouw, dataflows en componenten van het **PetersWorld / Vliegverkeer** platform.

```
┌─────────────────────────────────────────────────────────────────┐
│                    Browser Client (Desktop / Mobiel)            │
│                                                                 │
│  ┌────────────────────┐   ┌─────────────────┐   ┌────────────┐  │
│  │   Three.js 3D WebGL│   │  Web Audio /    │   │ Responsive │  │
│  │   (Scene & LOD)    │   │  HTML5 Media    │   │ UI Panelen │  │
│  └─────────┬──────────┘   └────────┬────────┘   └─────┬──────┘  │
│            │                       │                  │         │
└────────────┼───────────────────────┼──────────────────┼─────────┘
             │                       │                  │
             ▼                       ▼                  ▼
┌────────────────────────┐  ┌──────────────────┐  ┌───────────────┐
│ PDOK / Esri Satelliet  │  │ LiveATC Clusters │  │ Flightradar24 │
│ 25cm Luchtfoto Tegels  │  │ (d.liveatc.net)  │  │ Live ADS-B    │
└────────────────────────┘  └──────────────────┘  └───────────────┘
```

---

## 1. 3D WebGL Rendering (Three.js)
- **Scene Setup:**
  - `PerspectiveCamera` met gezichtshoek van 42° voor realistische dieptewaarneming.
  - Dynamische achtergrond met verlichtingsstelsel: `AmbientLight`, gerichte zonbelichting en een meebewegend `cameraLight` (headlight).
- **Satelliet Detail-Engine (Level of Detail - LOD):**
  - PDOK Hoge Resolutie 25cm Actueel WMS/WMTS service voor Nederland.
  - Wereldwijde fallback via Esri World Imagery.
  - Laadt dynamisch hogere resolutie tegels wanneer de camera inzoomt richting 300m en 30m hoogte.
- **Architectonische Luchthaven Modellen:**
  - Schiphol (EHAM): 6 landingsbanen met echte drempels, markeringen, ILS-aanvliegpaden, Schiphol Plaza, terminals 1, 2 en 3, pieren B t/m H/M, jet bridges en de 101m verkeerstoren.
  - Regionale velden: Rotterdam (EHRD), Eindhoven (EHEH), Maastricht (EHBK), Eelde (EHGG), Lelystad (EHLE) en Teuge (EHTE).

---

## 2. Audio Pipeline & LiveATC Integratie
- **Bron-architectuur:**
  - De streams worden direct gevoed vanaf de Icecast clusters van LiveATC:
    ```
    https://d.liveatc.net/${mount}?nocache=${Date.now()}
    ```
  - Mount-points:
    - `eham_twr_0624`: Kaagbaan / Aalsmeerbaan (118.100 MHz)
    - `eham_twr_042218l36r`: Polderbaan (118.275 MHz) & Baan 04/22 & 18L/36R
    - `eham_twr_18c36c`: Zwanenburgerbaan (119.900 MHz)
    - `eham_del`: Schiphol Delivery (121.980 MHz)
- **Voorkomen van Web Audio Demping:**
  - Zodra `AudioContext.createMediaElementSource(audioEl)` wordt gebruikt, schakelt de browser native audio output uit.
  - Daarom wordt de bronknoop altijd expliciet verbonden met `audioCtx.destination`:
    ```javascript
    this.mediaSourceNode.connect(this.audioCtx.destination);
    ```
- **WAV Opname Engine:**
  - Realtime PCM capture via `ScriptProcessorNode` / AudioWorklet voor gegarandeerd 16-bit 44.1kHz WAV-formaat zonder compressieverlies.

---

## 3. WebAssembly (WASM) Kern
- De kern bevat een gecompileerde WebAssembly binary (`petersworld.wasm`, 705 bytes).
- Functies in WASM:
  - `get_version()`: Retourneert de actuele build-versie integer.
  - `init_world(seed)`: Initialiseert de pseudorandom seed en coördinaten.
  - `update(dt_ms, speed_factor)`: Berekent vliegbewegingen en zonnetijdcycli met sub-milliseconde precisie.
- Validatie:
  - In `PetersWorld` wordt de WASM-binary lokaal gevalideerd via de macOS JavaScriptCore runtime (`jsc`), terwijl GitHub Actions op `ubuntu-latest` de build en publicatie naar GitHub Pages uitvoert.

---

## 4. UI Beheer & Resizing
- **Drag & Drop:**
  - Drag handlers op panelheaders met grensbeveiliging zodat vensters nooit buiten het scherm verdwijnen.
- **8-Kanten Resizer:**
  - 8 directionele grips (`n`, `s`, `e`, `w`, `nw`, `ne`, `sw`, `se`) voor vloeiende venstergrootte-aanpassingen.
- **Geheugen & Reset:**
  - Posities worden bewaard in `localStorage`.
  - De knop **`📐 Scherm Ordenen`** (sneltoets `X`) herstelt direct alle posities naar een ergonomische, overlap-vrije lay-out.
