# Wizard Chess — 3D Sanctum

![Three.js](https://img.shields.io/badge/Three.js-0.187-0f172a?style=flat-square&logo=threedotjs&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-7.0-1e293b?style=flat-square&logo=typescript&logoColor=3178c6)
![chess.js](https://img.shields.io/badge/chess.js-1.4.0-1e293b?style=flat-square)
![Blender GLB](https://img.shields.io/badge/Blender_5.3-5_Sculpted_Armies_(10_GLBs)-1e293b?style=flat-square&logo=blender&logoColor=ea7600)
![Vite](https://img.shields.io/badge/Vite-8.3-1e293b?style=flat-square&logo=vite&logoColor=ffd62e)
![Tauri v2](https://img.shields.io/badge/Tauri_v2-Windows_Desktop-1e293b?style=flat-square&logo=tauri&logoColor=ffc131)
![Vitest](https://img.shields.io/badge/Vitest-18%2F18_Passing-14532d?style=flat-square&logo=vitest&logoColor=white)

An interactive 3D Wizard's Chess web game featuring **6 playable 3D realms**, **5 Blender 5.3 sculpted `.glb` army sets (10 files — led by the organic high-poly Sovereign Reliquary v2 sculpts)** with procedural Three.js PBR fallback, **real-time planar marble reflections**, **selective HDR Bloom & Battle-Focus Bokeh**, **3D Reliquary Trophy Ledges**, **true piece dismemberment + scorch craters**, an in-game **3D Piece Sculpt** hot-swapper, **adaptive realm music & Web Audio SFX**, and a **non-blocking Alpha-Beta + Quiescence chess AI**.

*(TR)* **6 oynanabilir 3D diyar**, basrolde organik detayli **Sovereign Reliquary v2** setinin yer aldigi **5 farkli Blender 5.3 `.glb` satranc ordusu (10 dosya)** ve oyun ici **3D Piece Sculpt** degistiricisi, **gercek zamanli mermer tahta yansimalari**, **secici HDR Bloom ve Savaş Kamerası Bokeh derinligi**, **tahta kenari 3D esir rolikeri**, **gercek tas parcasi savrulmali Voronoi kirilma + soğuyan yanık kraterleri**, **adaptif muzik + Web Audio SFX** ve **Alpha-Beta + Quiescence yapay zekasi** ile gelistirilen etkilesimli 3D Wizard's Chess oyunu.

![Gothic Sanctum — Sovereign Reliquary 3D Wizard's Chess](docs/screenshots/01-gothic-sanctum.png)

---

## Visual Gallery / Ekran Goruntuleri

<table>
  <tr>
    <td width="50%" align="center">
      <img src="docs/screenshots/00-sovereign-studio.png" alt="Blender 5.3 Sovereign Reliquary Studio Lineup" />
      <br />
      <strong>Sovereign Reliquary (Blender 5.3 Studio Render)</strong>
      <br />
      <sub>Multi-part reliquary plinths, pleated velvet cloaks, winged Valkyrie silhouettes &amp; radiant halos</sub>
    </td>
    <td width="50%" align="center">
      <img src="docs/screenshots/04-frost-citadel.png" alt="Frost Citadel — Glacial Sovereign Override" />
      <br />
      <strong>Frost Citadel (Glacial Sovereign PBR Override)</strong>
      <br />
      <sub>Dynamic ice-marble, sapphire velvet cloaks, glowing crystal inlays &amp; falling snow</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="docs/screenshots/02-tactical-topdown.png" alt="Tactical Top-Down &amp; Legal Move Highlights" />
      <br />
      <strong>Tactical Top-Down &amp; Legal Moves</strong>
      <br />
      <sub>Elder Futhark runic board, glowing cyan legal move indicators, and dual braziers</sub>
    </td>
    <td width="50%" align="center">
      <img src="docs/screenshots/03-shogun-dojo.png" alt="Shogun Dojo — Shogunate GLB Army" />
      <br />
      <strong>Shogun Dojo (Shogunate GLB Army)</strong>
      <br />
      <sub>Urushi lacquer &amp; crimson samurai pieces, shoji lanterns, and drifting sakura petals</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="docs/screenshots/04-pharaoh-temple.png" alt="Pharaoh's Temple — Solar Dynasty GLB Army" />
      <br />
      <strong>Pharaoh's Temple (Solar Dynasty GLB Army)</strong>
      <br />
      <sub>Lapis lazuli &amp; solar gold pieces, hieroglyph border, and sun-lit sandstone pillars</sub>
    </td>
    <td width="50%" align="center">
      <img src="docs/screenshots/05-astral-observatory.png" alt="Astral Observatory — Celestial Archons GLB Army" />
      <br />
      <strong>Astral Observatory (Celestial Archons GLB Army)</strong>
      <br />
      <sub>Nebula stained glass, violet arcane braziers, astral sigils, and floating starlight</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="docs/screenshots/06-sanctum-lobby.png" alt="Sanctum Lobby" />
      <br />
      <strong>Sanctum Lobby</strong>
      <br />
      <sub>6 Realm cards, AI difficulty, Music Score selector, algebraic Move Command &amp; History</sub>
    </td>
    <td width="50%" align="center">
      <img src="docs/screenshots/07-checkmate-judgment.png" alt="Sanctum Judgment — Checkmate" />
      <br />
      <strong>Sanctum Judgment — Checkmate</strong>
      <br />
      <sub>Ornate Judgment overlay after Scholar's Mate capture shatter and defeated King bow</sub>
    </td>
  </tr>
</table>

---

## 6 Playable Realms & 3D Armies / 6 Diyar ve 3D Ordular

Every realm transforms the architectural columns, stained-glass moonlight beams, flaming braziers, runic board border, atmospheric particle system, combat VFX palette, 3D army geometry, and adaptive musical score (`src/themes.ts` + `src/ui/MusicEngine.ts`). You can also override the 3D piece sculpt in any realm via the **3D Piece Sculpt** selector in the Lobby (`Realm Default`, `Sovereign`, `Crusader`, `Samurai`, `Pharaoh`, `Astral`):

| Realm | Default Army | GLB Model Set | Board Runes | Atmosphere &amp; Particles | Adaptive Score |
|---|---|---|---|---|---|
| **Gothic Sanctum** | Sovereign Reliquary | `sovereign_white.glb` / `sovereign_black.glb` | Elder Futhark | Cathedral dust motes &amp; firelight | D Dorian Choir &amp; Video OST |
| **Shogun Dojo** | Shogunate | `samurai_white.glb` / `samurai_black.glb` | Samurai Mon &amp; Kanji | Drifting sakura petals &amp; shoji glow | Hirajoshi Pentatonic Koto &amp; Taiko |
| **Pharaoh's Temple** | Solar Dynasty | `pharaoh_white.glb` / `pharaoh_black.glb` | Egyptian Hieroglyphs | Desert sunbeams &amp; gold dust | Phrygian Dominant (Hijaz) Oud &amp; Ney |
| **Frost Citadel** | Glacial Guard (Sovereign) | `sovereign_*` (Glacial PBR + Gem override) | Elder Futhark | Falling snow &amp; aurora stained glass | Nordic Crystal Harp &amp; Glacial Winds |
| **Infernal Forge** | Obsidian Hellforge (Sovereign) | `sovereign_*` (Hellforge PBR + Gem override) | Elder Futhark | Rising forge embers &amp; magma windows | Deep Phrygian War Drums &amp; Brass |
| **Astral Observatory** | Celestial Archons | `astral_white.glb` / `astral_black.glb` | Astral Sigils | Floating starlight &amp; nebula glass | Lydian Celesta &amp; Cosmic Shimmer |

---

## Core Features / Temel Ozellikler

- **Blender GLB Armies + 3D Sculpt Hot-Swap + Procedural Fallback (`PieceFactory.ts`)**: Loads 5 articulated `.glb` army packs (`10` models in `public/models/*.glb`) generated via headless Blender 5.3 scripts (`Piece_<type>` / `Pivot_Body` / `Pivot_Head` / `Pivot_WeaponArm` / `Pivot_ShieldArm`), led by the **Sovereign Reliquary v2** sculpts (`build_sovereign_pieces.py`) featuring subdivision-smoothed visages, flowing 7-lock golden manes, double-subsurf draped cloaks, and dynamic realm overrides for stone, metal trim, velvet, and HDR emissive gems. Falls back seamlessly to procedural Three.js PBR rigs offline.
- **Planar Marble Reflections, Selective HDR Bloom & Battle-Focus Bokeh (`CathedralScene.ts`)**: Renders real-time linear-HDR board reflections (`Reflector` + `MarbleReflectorShader`) tuned for crisp dark-tile reflections without glare, selective `UnrealBloomPass` + `OutputPass` ACES filmic tone mapping on gems/runes/braziers/VFX, `Cinzel` gold-inlaid `A–H / 1–8` bezel coordinates, dual 15-socket **Reliquary Trophy Ledges** for 3D captured pieces, and smooth radial Battle-Focus bokeh on combat swoops.
- **Wizard's Chess Combat Choreography, Dismemberment & Shatter Physics (`PieceAnimator.ts`, `CombatFX.ts`)**: Per-archetype attack swings, knight arched leaps, camera shake, true dismemberment of captured piece sub-meshes alongside angular Voronoi stone/gold chunks and HDR gem sparks, cooling **Arcane Scorch Crater** decals at impact squares, volumetric smoke clouds, and defeated King bow animations on checkmate.
- **FIDE Chess Engine & Async Alpha-Beta AI (`ChessController.ts`, `ChessAI.ts`)**: Complete `chess.js` rule enforcement (castling, en passant, promotion, check/checkmate, stalemate, threefold repetition, undo with persistent 3D piece IDs) paired with an asynchronous Alpha-Beta AI (`Novice`, `Adept`, `Grandmaster`) featuring transposition tables, MVV-LVA move ordering, tapered Piece-Square Tables, and quiescence capture search.
- **Adaptive Music & Procedural Acoustics (`MusicEngine.ts`, `SoundFX.ts`)**: Supports both the extracted reference soundtrack (`public/audio/gothic_video_ost.mp3`) and 6 procedural Web Audio realm scores + ambient environments (`fire`, `wind-chimes`, `desert`, `blizzard`, `forge`, `cosmos`) that raise tension during Check, alongside zero-asset Web Audio stone/steel/brass SFX.
- **Glassmorphic Sanctum HUD (`HudOverlay.ts`, `styles.css`)**: Crisp `Cinzel` + `Inter` obsidian UI with inline SVG vector iconography, quick top-right Realm cycle & camera toggles, Sanctum Lobby with tactical FEN presets (`Standard Position`, `Scholar's Mate in 1`), direct algebraic/coordinate Move Command (`e4`, `Qxf7#`, `e2e4`), Pawn Promotion picker, and Judgment modal.

---

## Architecture / Mimari

```text
wizard-chess/
├── docs/
│   └── screenshots/                     # Widescreen (1280x800) showcase captures
├── public/
│   ├── audio/
│   │   └── gothic_video_ost.mp3         # Reference Gothic soundtrack
│   └── models/                          # Articulated Blender 5.3 GLB army packs (White & Black)
│       ├── sovereign_white.glb          # Sovereign Reliquary (White — collector-grade)
│       ├── sovereign_black.glb          # Sovereign Reliquary (Black — collector-grade)
│       ├── wizard_white.glb             # Crusader Order (White)
│       ├── wizard_black.glb             # Crusader Order (Black)
│       ├── samurai_white.glb            # Shogunate (White)
│       ├── samurai_black.glb            # Shogunate (Black)
│       ├── pharaoh_white.glb            # Solar Dynasty (White)
│       ├── pharaoh_black.glb            # Solar Dynasty (Black)
│       ├── astral_white.glb             # Celestial Archons (White)
│       └── astral_black.glb             # Celestial Archons (Black)
├── scripts/
│   └── blender/
│       ├── build_sovereign_pieces.py    # Headless Blender 5.3 generator for Sovereign Reliquary GLBs
│       ├── build_wizard_pieces.py       # Headless Blender generator for Crusader GLBs
│       └── build_theme_armies.py        # Headless Blender generator for Samurai, Pharaoh & Astral GLBs
├── index.html                           # App shell, Google Fonts (Cinzel, Inter), #canvas-root & #hud-root
├── package.json                         # Dependencies and npm scripts
├── tsconfig.json                        # Strict TypeScript (ES2022, Bundler resolution, noEmit)
├── vite.config.ts                       # Vite & Vitest configuration
└── src/
    ├── main.ts                          # Bootstrap, Raycaster input, move execution loop & window.__WIZARD_CHESS__
    ├── themes.ts                        # 6 complete 3D Realm configurations (lighting, board, particles, VFX)
    ├── types.ts                         # Shared domain types, theme IDs, and square-to-world coordinate helpers
    ├── engine/
    │   ├── ChessController.ts           # chess.js wrapper, persistent piece IDs, castling/EP/promotion & undo
    │   ├── ChessAI.ts                   # Non-blocking Alpha-Beta + Quiescence AI across 3 difficulty levels
    │   └── engine.test.ts               # Vitest unit test suite (18 tests covering rules, captures, undo & AI)
    ├── scene/
    │   ├── CathedralScene.ts            # Multi-realm 3D Sanctum, planar marble Reflector, HDR Bloom, Bokeh & trophy ledges
    │   └── CombatFX.ts                  # Move highlights, check halo, piece dismemberment, scorch craters & Voronoi shatter
    ├── pieces/
    │   ├── PieceFactory.ts              # GLTFLoader army loader + procedural 2K PBR sculpted fallback rigs
    │   └── PieceAnimator.ts             # Stone glide, knight leap, per-archetype attack swings & idle sway
    └── ui/
        ├── HudOverlay.ts                # Sanctum HUD, 6-Realm Lobby, Promotion picker & Judgment modal
        ├── MusicEngine.ts               # Dual-mode Video OST & 6 procedural Web Audio realm scores
        ├── SoundFX.ts                   # Procedural Web Audio sound effects synthesizer
        └── styles.css                   # Obsidian & accent-adaptive glassmorphic UI styles
```

---

## Quick Start & Commands / Kurulum ve Komutlar

```bash
# 1. Install dependencies / Bagimliliklari yukle
npm install

# 2. Start local Vite dev server (http://127.0.0.1:5173) / Gelistirme sunucusunu baslat
npm run dev

# 3. Type-check and build production bundle / Tip denetimi ve uretim derlemesi
npm run build

# 4. Preview production build locally / Uretim derlemesini onizle
npm run preview

# 5. Run Vitest unit test suite / Birim testlerini calistir
npm test
```

### Windows Desktop App (Tauri v2) / Windows Masaustu Uygulamasi

The project also builds as a native Windows desktop application using **Tauri v2 (Rust + WebView2)** with all 10 `.glb` armies and soundtrack bundled offline, dark title bar theming, Sovereign Crown desktop icons (`src-tauri/icons/`), and **`F11`** native fullscreen toggle:

```bash
# Run native desktop app in hot-reload dev mode
npm run desktop:dev

# Build standalone .exe + Windows NSIS & MSI installers
npm run desktop:build
```

Production build outputs:
- Standalone binary: `src-tauri/target/release/wizard-chess.exe`
- Windows NSIS Setup (`.exe`, English & Turkish installer): `src-tauri/target/release/bundle/nsis/Wizard Chess 3D Sanctum_1.0.0_x64-setup.exe`
- Windows Installer (`.msi`): `src-tauri/target/release/bundle/msi/Wizard Chess 3D Sanctum_1.0.0_x64_en-US.msi`

### Regenerating Blender GLB Armies (Optional)

The repository already ships pre-built `.glb` files in `public/models/`. If you have **Blender 5.x** installed and want to regenerate the 3D armies from Python (`bmesh`) sources:

```bash
blender --background --python scripts/blender/build_sovereign_pieces.py
blender --background --python scripts/blender/build_wizard_pieces.py
blender --background --python scripts/blender/build_theme_armies.py
```

---

## Controls / Kontroller

- **Select & Move**: Click a friendly piece (or its square) to preview cyan quiet-move discs and crimson capture rings, then click a highlighted destination — or drag and drop directly onto a valid square.
- **Camera**: Drag empty space or right-click drag to orbit, scroll wheel to zoom, or toggle between **Sanctum Orbit** (`player`) and **Tactical Top-Down** (`top-down`) via the top-right bar or Lobby.
- **Realms & Audio**: Click the Realm button in the top-right bar to cycle through all 6 3D realms live, or open **Lobby** to switch realms, hot-swap **3D Piece Sculpt** packs (`Realm Default`, `Sovereign`, `Crusader`, `Samurai`, `Pharaoh`, `Astral`), change AI difficulty (`Novice`, `Adept`, `Grandmaster`), flip sides (`White`/`Black`), pick Music Score (`Auto`, `Realm Score`, `Video OST`), enter SAN/coordinate moves directly, load tactical presets, or undo moves.
