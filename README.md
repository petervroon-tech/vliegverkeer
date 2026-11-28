# ✈️ Vliegverkeer — Samenvatting & Specificaties van PetersWorld

Welkom bij **Vliegverkeer**, de officiële documentatie- en referentie-repository waarin de architectuur, functionaliteiten, richtlijnen en ontwerpprincipes van **PetersWorld** (Realtime Vluchtradar Nederland & Schiphol Live ATC) zijn vastgelegd.

Live applicatie: **[https://petervroon-tech.github.io/PetersWorld/](https://petervroon-tech.github.io/PetersWorld/)**  
Documentatie portal: **[https://petervroon-tech.github.io/vliegverkeer/](https://petervroon-tech.github.io/vliegverkeer/)**

---

## 📋 Inhoudsopgave
1. [Wat is PetersWorld?](#-wat-is-petersworld)
2. [Kernvoorwaarden & Gebruikersrichtlijnen](#-kernvoorwaarden--gebruikersrichtlijnen)
3. [Live ATC Radio & Gescheiden Frequenties](#-live-atc-radio--gescheiden-frequenties)
4. [3D Radar & Vluchtopsporing](#-3d-radar--vluchtopsporing)
5. [Camerastanden & Baanzicht](#-camerastanden--baanzicht)
6. [Venster- en Schermbeheer](#-venster--en-schermbeheer)
7. [Technische Architectuur](#-technische-architectuur)
8. [Deployment & GitHub Online Standaard](#-deployment--github-online-standaard)

---

## 🌍 Wat is PetersWorld?

**PetersWorld** is een geavanceerde, interactieve 3D luchtvaartradar en luisterpost voor het Nederlandse luchtruim en de luchthavens Schiphol (EHAM), Rotterdam The Hague (EHRD), Eindhoven (EHEH), Maastricht (EHBK), Eelde (EHGG), Lelystad (EHLE) en Teuge (EHTE).

De applicatie combineert:
- **Fotorealistische 3D weergave** van Nederland met sub-meter luchtfoto's (PDOK 25cm Actueel en Esri World Imagery).
- **Vluchtopsporing** met identificatie van maatschappij, toesteltype, herkomst, bestemming, vlieghoogte, snelheid en baanallocatie.
- **100% Echte Live ATC Radio** via officiële Icecast audiostreams van de verkeerstoren en naderingsverkeersleiding.
- **WebAssembly (WASM)** compilatie voor razendsnelle berekeningen en statusvalidatie.

---

## 🎯 Kernvoorwaarden & Gebruikersrichtlijnen

Voor de ontwikkeling en werking van de applicatie gelden strikte voorwaarden:

### 1. 0% Computerstemmen — 100% Echte Menselijke Radio
- Er wordt **nooit** gebruikgemaakt van synthetische robot- of browserstemmen (`speechSynthesis`).
- Alle audio is uitsluitend afkomstig van de echte live radio-uitzendingen tussen verkeersleiders en piloten via actieve LiveATC clusters (`d.liveatc.net`).
- Tussen radiotransmissies heerst authentieke radiostilte (squelch).

### 2. Strikte Scheiding: Landings- vs Vertrekfrequenties
- **Landend verkeer:** Wordt uitsluitend gekoppeld aan pure landingskanalen (zoals *Polderbaan Toren 2 118.275 MHz* en *Final Director 124.875 MHz*). Hier stijgen **nooit** vliegtuigen op, waardoor de gebruiker tijdens het kijken naar landingen geen startklaringen hoort.
- **Vertrekkend verkeer:** Wordt gekoppeld aan *Kaagbaan Toren 1 (118.100 MHz)* en *Schiphol Departure (121.200 MHz)*.

### 3. UI Standaard: "Smooth, Donker & Nooit Lomp of Wit Vierkant"
- **Dark Glassmorphism:** Diepe donkere glas-esthetiek (`rgba(8, 18, 36, 0.94)` met `backdrop-filter: blur(14px)`).
- **Afgeronde vormen:** Zachte hoeken, strakke borders (`rgba(56, 189, 248, 0.26)`), geen harde witte vlakken of pop-ups.
- **Kleurcodering van vliegtuigen:**
  - 🟢 **Donkergroen (`#15803d`):** Dalende toestellen (Landing / Approach).
  - 🟡 **Donkergeel (`#ca8a04`):** Stijgende toestellen (Departure / Takeoff).
  - 🟣 **Donkerpaars (`#6b21a8`):** Overvliegende toestellen op kruishoogte (Overflight / En route).

### 4. Mobile & Tablet: Single-Focus Intent ("KISS")
- Vingerbediening met ruime touch hit-targets.
- Responsieve bottom-sheets op iPad, iPhone en Android.
- Directe feedback op acties en knoppen (geen vage haperingen).

### 5. Deployment: Uitsluitend Online via GitHub
- Geen lokale servers; alle code bouwt en deployt geautomatiseerd via GitHub Actions naar GitHub Pages.

---

## 📻 Live ATC Radio & Gescheiden Frequenties

### Twee Luistermodi:
1. **`🎯 Alleen dit vliegtuig`:**  
   Richt de live radio-uitzending direct op de specifieke toren- of naderingsfrequentie van het geselecteerde toestel.
2. **`📻 Alles uitluisteren`:**  
   Vrij schakelen tussen alle Schiphol torens en regionale Nederlandse vliegvelden via het dropdown-menu.

### Belangrijkste Frequenties Schiphol:
| Baan / Functie | Frequentie | Beschrijving |
| :--- | :--- | :--- |
| **Polderbaan Toren 2 (18R)** | `118.275 MHz` | **Uitsluitend Landingen** (geen vertrek) |
| **Final Director** | `124.875 MHz` | ILS Lijnoplijning (alleen nadering) |
| **Kaagbaan Toren 1** | `118.100 MHz` | Primaire startbaan & vertrekkend verkeer |
| **Zwanenburgerbaan Toren 3** | `119.900 MHz` | Baan 18C/36C operaties |
| **Schiphol Departure Noord** | `121.200 MHz` | Uitklimmend vertrekkend verkeer |
| **Amsterdam Radar** | `124.300 MHz` | Bovenste luchtruim Nederland |
| **Schiphol Delivery** | `121.980 MHz` | Vlucht- en routeklaringen |

### Ingebouwde WAV Recorder:
- Neemt live radiocommunicatie direct op in ongecomprimeerd WAV-formaat (`.wav`).
- Automatische bestandsnaamgeving met datum, tijd, callsign en frequentie.

---

## ✈️ 3D Radar & Vluchtopsporing

Alle toestellen in het Nederlandse luchtruim worden continu gevolgd via live ADS-B data en voorzien van duidelijke kleurcodering op zowel het 3D-icoon als het sleepspoor:

- 🟢 **Donkergroen (`#15803d`):** Dalend verkeer (Landing / Approach), gekoppeld aan de actieve landingsbaan (zoals Polderbaan 18R).
- 🟡 **Donkergeel (`#ca8a04`):** Stijgend verkeer (Departure / Takeoff), gekoppeld aan de vertrekbaan (zoals Kaagbaan 24).
- 🟣 **Donkerpaars (`#6b21a8`):** Overvliegend verkeer op kruishoogte (En route).

De **Flightradar Card** toont bij selectie direct roepnaam, registratie, maatschappij, toesteltype, hoogte, grondsnelheid, koers en de actieve start- of landingsbaan.

---

## 📷 Camerastanden & Baanzicht

| Sneltoets | Modus | Beschrijving |
| :---: | :--- | :--- |
| **`1`** | **`🔍 30m Grond`** | Camera op 30 meter hoogte boven de grond of de baandrempel. |
| **`2`** | **`🛬 300m Baan`** | Baanzicht overzichtscamera op 300 meter boven de landingsbaan. |
| **`C`** | **`🛩️ Cockpit`** | Zicht vanuit de cockpit recht vooruit in de vliegrichting. |
| **`F`** | **`✈️ Volg Vliegtuig`** | Vloeiende achtervolgingscamera op 30 meter achter het toestel. |
| **`3`** | **`🛰️ Satelliet NL`** | Volledig overzicht van Nederland en omliggende sectoren. |

---

## 📐 Venster- en Schermbeheer

Alle panelen binnen de applicatie zijn ontworpen voor maximale gebruikersvrijheid:
- **Drag & Drop:** Sleep panelen vrij aan de header over het scherm.
- **8-Kanten Resizing:** Vergroot of verklein panelen aan alle randen en hoeken.
- **Minimaliseren:** Klap panelen in tot compacte titelbalken om het 3D uitzicht vrij te houden.
- **Scherm Ordenen (toets `X`):** Eén klik op `📐 Scherm Ordenen` zet alle verplaatste panelen direct netjes en overzichtelijk terug naar hun standaardposities zonder overlap.

---

## 🛠️ Technische Architectuur

- **Rendering:** Three.js (WebGL) met ACESFilmic ToneMapping, PBR materialen en OrbitControls met inertie-demping.
- **Satelliet Engine:** Dynamische Level-of-Detail (LOD) koppeling met PDOK 25cm Hoge-Resolutie Luchtfoto en Esri Imagery.
- **Audio Pipeline:** HTML5 MediaElement gekoppeld aan de actieve LiveATC stream (`https://d.liveatc.net/${mount}`), met veilige Web Audio doorverbinding naar `audioCtx.destination` en universele ontgrendeling voor Safari, Chrome en Edge.
- **WASM Acceleratie:** Hand-geoptimaliseerde WebAssembly bytecode (`petersworld.wasm`) gecompileerd via `build.py` voor realtime simulatieticks en versiecontrole.
- **CI/CD:** GitHub Actions workflow bouwt en test bytecode en publiceert automatisch naar GitHub Pages.

---

## 🚀 Deployment & GitHub Online Standaard

Alle wijzigingen worden direct via GitHub gepubliceerd zonder lokale servers:
- **Automatische build & deploy:** `.github/workflows/deploy.yml` draait bij elke push naar `main`, valideert via `build.py` de documentatie en `version.json`, en publiceert direct naar GitHub Pages.
- **Live synchronisatie:** De portal controleert periodiek `version.json` en toont alle actuele functionaliteiten in het `💡 Help`-venster met de badge `✓ Altijd Actueel`.

---

## 📄 Licentie & Eigendom

Ontwikkeld door en voor **Peter Vroon** ([@petervroon-tech](https://github.com/petervroon-tech)).  
Gepubliceerd voor persoonlijk spotters- en educatief gebruik.
