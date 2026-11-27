# 📋 Specificaties & Kwaliteitseisen — Vliegverkeer

Dit document definieert alle bindende specificaties en kwaliteitseisen die gelden voor de visualisatie en audio van **PetersWorld** en het **Vliegverkeer** project.

---

## 1. UI & Visuele Vormgeving
- **Thema:** "Dark Glassmorphism"
  - Achtergrond: `#030712` (diep nachtblauw/zwart).
  - Panelen: `rgba(8, 18, 36, 0.94)` met `backdrop-filter: blur(14px)`.
  - Randen: `1px solid rgba(56, 189, 248, 0.26)`.
  - Typografie: San-Francisco / Segoe UI (`var(--sans)`) voor labels, SFMono / Consolas (`var(--mono)`) voor data, roepnamen en frequenties.
- **Vormen:**
  - Knoppen en statusbadges hebben afgeronde hoeken (`border-radius: 6px` tot `14px`) of pil-vormen.
  - Nooit harde, witte, ondoorzichtige vierkanten of storende pop-ups.
- **Luchthavengebouwen:**
  - Terminals, pieren en hangars zijn voorzien van procedurele fotorealistische glasgevels en donkere bitumen daken.
  - 0% felgeel of storende neonvlakken.

---

## 2. Vliegtuigstatussen & Kleuren
Vliegtuigen worden visueel gecategoriseerd op basis van hun actuele vluchtfase:
1. **Dalend Verkeer (Landing / Approach):**
   - Kleur: 🟢 `#15803d` (Donkergroen).
   - Icoon: `🛬`.
   - Criterium: Daalsnelheid < -300 ft/min of naderend binnen ILS-kegel van de bestemmingsluchthaven.
2. **Stijgend Verkeer (Departure / Takeoff):**
   - Kleur: 🟡 `#ca8a04` (Donkergeel).
   - Icoon: `🛫`.
   - Criterium: Klimsnelheid > 300 ft/min na vertrek vanaf een Nederlandse luchthaven.
3. **Overvliegend Verkeer (Cruise / En route):**
   - Kleur: 🟣 `#6b21a8` (Donkerpaars).
   - Icoon: `✈️`.
   - Criterium: Kruishoogte boven het Nederlandse luchtruim.

---

## 3. Audio & Live Verkeersleiding (ATC)
- **Bron:** Uitsluitend authentieke live Icecast streams via het Schiphol cluster `https://d.liveatc.net/`.
- **Geen Spraaksynthese:** De Web Speech API (`speechSynthesis`) is strikt uitgeschakeld om elke vorm van robot- of computerstemmen uit te sluiten.
- **Frequentiescheiding:**
  - Landende toestellen worden gekoppeld aan de landingsbanen (Polderbaan Toren 18R `118.275 MHz` en Final Director `124.875 MHz`).
  - Vertrekkende toestellen worden gekoppeld aan de startbanen (Kaagbaan Toren `118.100 MHz` en Departure `121.200 MHz`).
- **Web Audio Routering:**
  - Audiobronnen moeten altijd ongehinderd zijn doorverbonden met `audioCtx.destination` om demping van de luidsprekers te voorkomen.
  - Eerste gebruikersinteractie (`click`, `pointerdown`, `touchstart`) ontgrendelt de audio-context automatisch.

---

## 4. Bediening op Mobiel & Tablet ("KISS")
- **Touch-Targets:** Vliegtuigen en knoppen hebben een vergrote aanraaksfeer voor vingers op touchscreens.
- **Bottom-Sheets:** Panelen vouwen op tablets en smartphones soepel uit vanaf de onderkant.
- **Directe Feedback:** Elke actie geeft direct een visuele of hoorbare statusverandering (geen vage haperingen).

---

## 5. Deployment & Releasebeheer
- **Platform:** GitHub Pages met HTTPS.
- **CI/CD:** Automatische build en deploy pipeline via GitHub Actions.
- **Cache-Busting:** Automatische versieverhoging in `version.json` zodat browsers altijd de nieuwste code laden.
