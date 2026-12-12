# DMD GIF Converter — Historique des versions (Changelog)

## [V8.0.20] - 2026-12-12 (Moteur Headless de Conversion Marquee LED Pixel-Perfect & Mode CLI `--marquee`)
### Ajouté & Amélioré
- **Moteur Headless de Rendu Marquee LED Multi-Résolution (`marquee_renderer.py`, `api.py`, `dmd_gif_converter/__init__.py`)** : Centralise toute la conversion de marquees LED pixel-perfect (`16..512` L × H, YOKO & TATE) dans `dmd_gif_converter` via `DmdMediaProcessor.process_marquee()`, `render_marquee_bytes()`, `render_marquee_file()`, `choose_auto_marquee_mode()` et `is_valid_marquee_binary()` — incluant la décontamination alpha sur noir pur `#000000`, le rattrapage des SVG sombres sur fond transparent, le détourage intelligent des fonds clairs, le boost contraste/saturation LED, l'export `.png` non-entrelacé et l'export `.gif` défilant à palette globale réservé strictement aux vrais posters verticaux (`aspect < 0.90`, ou `< 1.05` en fallback jaquette) et bandeaux ultra-larges (`> panel_aspect * 1.65`).
- **Mode CLI-First `--marquee` (`cli.py`)** : Ajout des options `--marquee`, `--marquee-out`, `--marquee-width`, `--marquee-height` et `--marquee-strategy` pour convertir directement un logo ou visuel en marquee LED depuis le terminal.

## [V8.0.19] - 2026-11-25 (Détection Pillarbox Plage TV, Overscan Matériel & Verrouillage Horizontal Caméra)
### Corrigé & Amélioré
- **Détection Autonome des Bandes Noires Plage TV, Watermarks & Overscan Matériel Fin (`analysis.py`, `analyzer.py`)** : Remplace le seuil mono-pixel `gray > 15` par un profil colonnaire luminance/chrominance sur 256 colonnes (`_measure_frame_pillarbox_bounds`) et un verrouillage géométrique temporel (`_resolve_pillarbox_margins`) évalués avant `_is_dark_frame`, éliminant les bandes noires YUV en plage limitée (`Y=16..28`), les pillarbox avec logos de coin ainsi que les fines bandes noires d'overscan matériel (`>= 1,2 %`, ex. les `8 px` masqués à gauche sur NES/Master System) tout en protégeant les fonds sombres/nocturnes/aquatiques et en conservant le rognage même sans ROI initial.
- **Bornage Horizontal Strict de la Détection, du Panoramique Caméra & du Rognage (`analyzer.py`, `tracker.py`, `camera.py`)** : Applique un arrondi intérieur strict (`ceil`/`floor`) sur `effective_frame_left`/`effective_frame_w`, restreint les découpes de `DetectionStage` à la zone active, verrouille les bornes horizontales dans `CameraBuilderStage` et élimine tout débordement d'arrondi dans `_crop_frame` afin qu'aucune bordure latérale ne bouge lors des mouvements de caméra.

## [V8.0.18] - 2026-11-25 (Suivi Global des Sprites 2D, Verrouillage Anti-Hijack & Détection Autonome du Mode Platformer)
### Corrigé & Amélioré
- **Détection Globale des Petits Sprites, Continuité 2D & Verrouillage Anti-Hijack (`detector.py`, `tracker.py`)** : Généralise la détection des sprites compacts 8/16 bits (`< 1,5 %` de l'écran), la continuité de trajectoire 2D `(expected_cx, expected_cy)`, le filtrage des petits projectiles/bulles (`expected_h`, `< 48 %` du héros), la saillance chromatique et la probation anti-changement de cible (`ValidationStage`) à **toutes** les scènes d'action/sprites hors portraits (`is_sprite_action_mode` : plateformes, jeux aquatiques en nage libre, top-down, shoot'em up) tout en gardant l'ancrage au sol `_FloorEstimator` spécifique à `platformer_mode`.
- **Compensation Globale du Défilement Caméra & Suivi `10 Hz` + Patch NCC (`detector.py`, `tracker.py`)** : Active la compensation de scrolling 2D par corrélation de phase (`cv2.phaseCorrelate`, `_build_scroll_compensated_mask`) et le suivi rapide `~10 Hz` complété par corrélation locale NCC (`< 0,25 ms`) sur toutes les scènes de sprites afin d'isoler le joueur face aux tuyaux, nuages, récifs ou murs en défilement.
- **Détection 100 % Autonome de `platformer_mode` & Poursuite Verticale Progressive (`analysis.py`, `camera.py`, `tracker.py`, `pipeline.py`)** : Enrichit `_smart_auto_crop_decision` (75e centile du sol bas) pour détecter automatiquement `platformer_mode` (`scene_type=""`) même lorsque le joueur enchaîne les sauts sur les plateformes hautes, adapte `_FloorEstimator` sur l'enveloppe basse (80e centile), réduit `roi_history` des sprites à `~0,22 s` et applique un lissage vertical proportionnel (`_smooth_platformer_camera`) sans impacter les plans portraits/dialogues (`face_priority_mode=True`).

## [V8.0.17] - 2026-11-23 (Défilement Panoramique Automatique des Affiches & Marquees dans l'UI / CLI)
### Ajouté & Corrigé
- **Détection Automatique d'Images Statiques & Défilement Panoramique selon la Résolution (`core.py`, `batch_orchestrator.py`, `api.py`)** : L'import d'images fixes (`.png`, `.jpg`, `.jpeg`, `.webp`, `.bmp`, `.tif`, `.tiff` et `.gif` statiques à 1 frame) dans l'interface ou en CLI avec **« Let Me Handle It »** (ou **Auto-Action**) contourne désormais automatiquement le suivi vidéo YOLOv8 à 1 frame et bascule directement sur le défilement panoramique zéro bande noire adapté à la dalle (`haut → bas` sur dalles horizontales YOKO `128×32` / `128×64` / `256×64`, `gauche → droite` sur dalles verticales TATE `64×128` / `32×128`, rognage haut/bas forcé à `0 %`, normalisation EXIF, pré-composition de la transparence RGBA/palette sur noir pur `#000000` et bouclage FFmpeg `-loop 1` pour les JPEG/PNG/WebP).
- **Import d'Affiches & Aperçu Temps Réel dans l'UI (`left_panel.py`, `preview_player.py`)** : Ajout des formats d'image (`PNG`, `JPG`, `WEBP`, `BMP`, `TIFF`) et de l'icône `🖼` au sélecteur de fichiers, décodage instantané Pillow sans clignotement noir d'une seconde dans l'aperçu source, masquage automatique des curseurs de découpe temporelle vidéo (`Trim`) sur les images fixes, et affichage de l'indicateur `« 🖼️ Poster Panorama »` enchaînant directement sur la simulation DMD animée.

## [V8.0.16] - 2026-11-21 (Applications de Bureau Autonomes Sans Dépendance Windows `.exe` & macOS `.dmg`)
### Ajouté
- **Exécutables Clé-en-Main Windows `.exe` & macOS `.dmg` (`release.yml`, `build_desktop_ui.py`)** : Génération CI/CD automatisée et validée par auto-test d'applications autonomes (`DMD_GIF_Converter_Windows_x64.exe` et `DMD_GIF_Converter_macOS_arm64.dmg`) embarquant Python, CustomTkinter, OpenCV, ONNX Runtime, le modèle `yolov8n.onnx`, les polices pixel-art ainsi que `ffmpeg` + `ffprobe` portables isolés — aucune installation externe requise.

## [V8.0.11] - 2026-10-28 (Priorité au Sprite sur Sol Profond & Loi de la Ligne de Sol Imaginaire)
### Corrigé & Amélioré
- **Loi de la Ligne de Sol Imaginaire pour Grands Sprites (`camera.py`, `tracker.py`)** : Remplace le suivi de tête image-par-image des grands sprites (`standing_h > 0.79 * crop_h`, Platformer & VS Fighting) par une **ligne de sol imaginaire verrouillée** remontée au niveau des genoux/cuisses (`active_floor_y = floor_y - (standing_h - max_fit_h)`) jusqu'à cadrer le visage avec `_PLATFORMER_HEAD_PAD_RATIO = 0.11` (~3,5 px DMD d'air au-dessus de la tête) et 3 à 4 px de sol maximum (`platformer_floor_ratio = 0.90`). Cette ligne de sol imaginaire reste immobile lors des accroupissements/attaques, accompagne les grands sauts sans couper la tête, revient exactement au point de référence à la réception, et se ré-ancre sur les genoux lors d'un changement de plateforme.
- **Priorité au Sprite face aux Sols Profonds (`FloorEstimationStage`, `ReadabilityScoreStage`, `CameraBuilderStage`, `pipeline.py`, `detector.py`)** : Plafonne les dilatations verticales parasites de boîtes englobantes dans le sol profond à `standing_h`, rejette les briques/motifs horizontaux détectés sous la surface du sol, verrouille instantanément la première vraie détection même tardive sans remontée lente depuis `0.80 * frame_h`, réserve `18 %` de marge haute dans le zoom platformer, accélère le dégagement vertical anti-coupe de tête et empêche `ReadabilityScoreStage` de figer la caméra dans les briques texturées du sol au détriment d'un personnage sur fond de ciel uni.

## [V8.0.10] - 2026-10-28 (Loi Unifiée Petits vs Grands Sprites & Rejet des Décors Pixel-Art)
### Ajouté & Amélioré
- **Loi Continue Unifiée Petits Sprites vs Grands Sprites (`_build_camera_rect`, `TrackingEngine._clip_to_face_roi`, `analyzer.py`, `api.py`)** : Unifie les scènes `platformer` et `fighting_2d` autour d'une règle géométrique unique pilotée par `sprite_height / crop_h` (avec support de `scene_type_hint` explicite dans `DmdClipConfig`) :
  - **Petits & Moyens Sprites (`h <= 0.84 * crop_h`)** : Conserve le verrouillage calme sur la ligne de sol (`platformer_floor_ratio = 0.90`, tête + pieds + sol visibles).
  - **Grands Sprites (`h > 0.84 * crop_h`)** : Cible la moitié haute du personnage avec le visage ancré près du bord supérieur (`cy = (y - 0.06 * crop_h) + 0.5 * crop_h`) aussi bien en VS Fighting qu'en Platformer à grands sprites, autorisant la ligne de sol hors-champ en bas tout en conservant la descente rapide inter-plateformes.
- **Rejet des Arches de Décor Pixel-Art & Panneaux de Bordure (`detector.py`, `analysis.py`, `scene_types.py`)** : Active le filtrage `platformer_mode` dès `_run_scan` pour `"platformer"` et `"fighting_2d"`, pénalise les fausses détections YOLO sur les décors larges (`bw_norm > 0.40` ou `area_norm > 0.22`), réduit le poids des éléments de décor collés aux bords latéraux (`cx_norm < 0.07` ou `> 0.93`, poids `0.35`) et étend `is_grounded_2d_sprite` jusqu'à `fill_ratio < 0.62` pour les grands combattants Neo-Geo / CPS.

## [V8.0.9] - 2026-10-28 (Correctif Critique Troncature Vidéo Platformer Sans Intro)
### Corrigé
- **Troncature Vidéo lors des Descentes Platformer Sans Intro (`auto_action/pipeline.py`)** : Suppression d'un `import CamRect` local redondant dans `if intro_frames > 0:` au sein de `processor_thread()`. Lorsque `intro_duration == 0.0` (mode serveur headless / DMD Media Showcase), Python masquait le symbole global `CamRect` dans toute la fonction, provoquant une `UnboundLocalError` dès la première descente de plateforme (`> 4 %` de la hauteur) et tronquant les vidéos de jeux entre `0,2 s` et `2,2 s`. Couvert par le test de non-régression `test_preprocess_platformer_zero_intro_downward_drop_does_not_truncate`.

## [V8.0.8] - 2026-10-28 (Descente Réactive sur Plateformes Basses & Lissage Asymétrique)
### Corrigé & Amélioré
- **Convergence Rapide vers les Plateformes Inférieures (`_FloorEstimator`, `HistorySynthesisStage`)** : Ajout d'une attaque descendante asymétrique (`_ALPHA_DROP = 0.62`, `_ALPHA_DROP_CONFIRMED = 0.80` dès la 2ème détection basse consécutive tout en préservant le rejet des pics de bordure et le maintien immobile en saut `_ALPHA_RELEASE_JUMP = 0.01`) et purge des positions hautes obsolètes de `roi_history` lors d'une chute franche (`> 8 %` de la hauteur) afin d'éliminer l'inertie due au sous-échantillonnage.
- **Vitesse de Poursuite Descendante & Marge de Pieds (`_build_camera_rect`, `CameraBuilderStage`, `pipeline.py`)** : Alignement de la marge basse sur `1.0 - platformer_floor_ratio`, hystérésis/vitesse asymétriques en mode platformer (`dead_y = 3,5 %` et `max_step_y = max(8.0, 0.34 * ch)` en descente contre `8,5 %` et `0.08 * ch` en montée) et plafonnement du lissage vertical externe à `0.30` lors des descentes de plateforme.
- **Pondération Playfield en Chute (`_FrameDetector`)** : Assouplissement ciblé de la pénalité de distance au sol lorsque le joueur descend sous une plateforme haute dans l'aire de jeu valide (`bottomness <= 0.94`, `0.55 + 7.5 * exp(-dist * 4.0)`), tout en maintenant le verrouillage strict vers le haut et en bordure inférieure (`> 0.94`).

## [V8.0.7] - 2026-10-28 (Durcissement Bundle Portable Windows & Colorimétrie Images Statiques)
### Corrigé & Amélioré
- **Décodage Direct des Images Statiques en Auto-Colorimétrie (`colorimetry._sample_frames`)** : Décode les fichiers `.png`, `.jpg`, `.jpeg`, `.webp`, `.bmp` et `.tiff` directement via `numpy.fromfile` + `cv2.imdecode` (repli `cv2.imread`) sans passer par `cv2.VideoCapture`, éliminant les erreurs C++ OpenCV/FFmpeg `Could not find decoder for codec_id=61` sous Windows tout en supportant les chemins Unicode.
- **Validation Conditionnelle des Polices (`core.process_file`)** : N'exécute la vérification `font_path.exists()` et le log `[TEXT  ] Font file ... not found` que lorsque `text_overlay_enabled` est actif avec un texte non vide, supprimant les faux messages d'erreur dans les exécutables figés PyInstaller (`_internal`).
- **Déduplication des Logs en Mode Serveur Embarqué (`quiet_terminal_log`)** : Ajout de l'option `quiet_terminal_log` (`False` par défaut en CLI/GUI autonome) permettant aux serveurs hôtes dotés de handlers Python `logging` d'éviter la double impression sur `stderr`.

## [V8.0.5] - 2026-10-28 (Stabilisation de la Caméra Platformer & Anti-Indécision)
### Corrigé & Amélioré
- **Filtrage Strict des Frames Sous-Échantillonnées (`FloorEstimationStage`, `HistorySynthesisStage`)** : Empêche la réinjection des boîtes mises en cache lors du sous-échantillonnage YOLO (`subsample_frames > 1` ou `auto_fast_tracking`) dans `_FloorEstimator` et `roi_history`, éliminant les faux déclenchements de posture haute au sommet d'un saut.
- **Verrouillage Vertical Calme sur le Sol (`_build_camera_rect`)** : Restauration du cadrage vertical `_auto` nominal hors mode platformer et maintien strict de `cy = cy_floor` pour tous les déplacements et sauts compris dans la fenêtre DMD ancrée au sol (intervention uniquement en cas de franchissement réel des bords de la fenêtre).
- **Continuité Horizontale du Sujet & Affinité de Sol Renforcée (`_FrameDetector`)** : Ajout d'une pondération de continuité horizontale `expected_cx` (`1.0 + 0.90 * exp(-dx_norm * 5.0)`) et renforcement de la préférence au sol actif (`0.05 + 8.0 * exp(-dist_to_floor * 7.5)`) pour supprimer les allers-retours d'indécision entre le joueur et les ennemis/partenaires secondaires.
- **Fenêtre de Posture Raffermie & Zone Morte Trépied Élargie (`_FloorEstimator`, `CameraBuilderStage`)** : Exige `>= 6` détections fraîches à faible dispersion (`<= 4,5 %` de la hauteur, `_ALPHA_RELEASE_JUMP = 0.01`, `_ALPHA_ATTACK = 0.24`) avant de remonter vers une plateforme supérieure, avec hystérésis trépied élargie en mode platformer (`dead_x = 6,5 %`, `dead_y = 8,5 %`).

## [V8.0.4] - 2026-10-28 (Suivi de Sol Bidirectionnel Platformer & Protection de la Tête)
### Corrigé & Amélioré
- **Estimateur de Sol Bidirectionnel Sensible à la Posture (`_FloorEstimator`)** : Évolution du suivi de sol d'un simple EMA asymétrique descendant vers un estimateur bidirectionnel (`_ALPHA_ATTACK = 0.25`, `_ALPHA_RELEASE_JUMP = 0.04`, `_ALPHA_RELEASE_STANCE = 0.28`). Ré-ancre dynamiquement la caméra vers le haut sur les plateformes élevées confirmées (dispersion sur 5 frames `<= 9 %` de la hauteur ou 9 échantillons élevés consécutifs), verrouille immédiatement la première vraie détection après des frames initiales `None`, et rejette les pics isolés d'une frame en bordure inférieure (`rb >= 0.96 * frame_h`).
- **Ratio de Sol Platformer (`platformer_floor_ratio = 0.90`)** : Relèvement de l'ancrage de sol par défaut de `0.80` à `0.90` (~3 px de sol visible sur une dalle DMD de 32 px de haut) afin que les dalles de sol épaisses ne consomment plus le budget vertical au détriment de la tête du joueur.
- **Enveloppe de Visibilité Tête / Pieds (`_build_camera_rect`)** : Ajout de gardes explicites de marge haute (`headroom`) et basse (`footroom`) dans `_build_camera_rect` (avec repli haut du corps `y + 0.45 * h` pour les grands sprites et filtrage des explosions plein écran) garantissant la visibilité complète du personnage lors des changements de plateforme.
- **Suppression Morphologique des Bandes de Sol & Pondération Playfield (`_FrameDetector`)** : Suppression par ouverture morphologique (`cv2.MORPH_OPEN`) des larges bandes horizontales de sol/HUD en défilement (`>= 38 %` de la largeur) sur les masques de mouvement, et pondération verticale équilibrée de l'aire de jeu (`0.50..0.92` et plateformes hautes `0.30..0.50`) pour YOLOv8 et la détection de mouvement (validé par 15 tests unitaires dans `tests/engine/test_platformer_framing.py`).

## [V8.0.3] - 2026-10-27 (Panoramique Déterministe TATE/YOKO & Zoom-to-Cover Zéro Bande Noire)
### Ajouté & Amélioré
- **Axe de Défilement Panoramique Déterministe (`resolve_panorama_scroll_axis`)** : Ajout de la fonction publique `resolve_panorama_scroll_axis()` et du paramètre `scroll_direction` (`"auto"`, `"horizontal"`, `"vertical"`). En mode `"auto"`, les dalles verticales TATE (`height > width`, ex. `64×128`, `32×128`) défilent toujours de gauche à droite, les dalles horizontales YOKO (`width > height`, ex. `128×32`, `128×64`, `256×64`) défilent toujours de haut en bas, et les dalles carrées (`64×64`) s'adaptent automatiquement au ratio paysage/portrait de la source.
- **Zoom-to-Cover Uniforme & Zéro Bande Noire** : Mise à l'échelle Lanczos uniforme 1:1 (`force_original_aspect_ratio=increase` + découpe exacte) garantissant l'absence totale de bandes noires, une distance minimale de travelling en mode `force_panorama_scroll`, et un centrage propre sur l'axe perpendiculaire en cas de zoom.
- **Composition Alpha sur Noir Pur** : Aplatissement préalable des images RGBA, LA et à palette transparente sur fond noir pur (`#000000`) dans `DmdMediaProcessor.process_image_panorama` avant l'encodage FFmpeg.

## [V8.0.2] - 2026-10-25 (Calibration Gros Plan sur la Bande Yeux-Bouche)
### Corrigé
- **Bande Expressive Canonique (`closeup_eye_mouth_fractions`)** : Calibration verticale des gros plans YOLOv8 `person` sur `[0.23..0.61]*rh` (centre `0.42*rh`) pour les portraits larges/carrés avec mise à l'échelle progressive sur les plans buste (`1.0 < aspect <= 1.4`), éliminant la dérive vers le nez/menton et conservant simultanément les yeux et la bouche sur les afficheurs DMD 4:1 et 2:1.

## [V8.0.1] - 2026-10-25 (Protection Front Gros Plan & Isolation Platformer)
### Corrigé
- **Cadrage Gros Plan & Garde Platformer** : Ancrage des portraits rapprochés (`talking_closeup` et gros plans implicites `aspect <= 1.4`) sur la zone expressive yeux-bouche plutôt que sur le front/cheveux, augmentation de la marge basse visage (`25 %`), et désactivation stricte de `face_priority` lorsque `platformer_mode=True`.

## [V8.0.0] - 2026-10-23 (Librairie Headless, API Streaming V3, Vidéo Haut FPS & Cadrage Robuste)
### Ajouté
- **Cœur Headless & Librairie Python Pip** : Exécution headless complète sans dépendance Tkinter/X11 pour conteneurs Docker, microservices et orchestrateurs.
- **Génération Directe de Flux RGB565 (`DMDS`)** : Export natif de binaires de flux RGB565 pour matrices LED HUB75.
- **Déblocage de la Durée et des Framerates** : Prise en charge des durées de vidéo jusqu'à 120s et jusqu'à 60 FPS sans quantification GIF forcée à 25 FPS.
- **Stabilisation du Cadrage Auto-Action** : Amélioration du centrage dynamique sur les sprites et lignes d'action pour jeux de plateforme et rétro arcade.

## [V7.1.0] - 2026-06-17 (AI Moments V2, Thread Safety, Refonte UI, Tests)
### Corrigé
- **Scoring AI Moments** : Restauration de l'intégration complète des sliders de l'interface (`w_action`, `w_character`, `w_epic`, `w_dmd`, `w_loopable`). Le moteur construit désormais dynamiquement sa stratégie de score (`ScoringStrategy`) pour correspondre aux paramètres de l'utilisateur plutôt que d'utiliser un preset codé en dur, ce qui permet de pénaliser explicitement les textes/génériques.
- **Race Conditions de la Preview DMD** : Correction d'un problème critique de multithreading où le passage rapide d'une vidéo à l'autre poussait les processus FFmpeg en arrière-plan à écraser l'état de l'interface avec "Error opening input files". Remplacement des interruptions `threading.Thread` par des jetons d'ID de génération (`_dmd_gen_id`).
- **Vitesse d'extraction AI Moments** : Restauration de l'extraction instantanée des moments vers les fichiers temporaires grâce à l'utilisation correcte de la copie de flux (`-c copy`) et du fast-seek (`-ss` placé avant `-i`).


### Ajouté
- **Auto Fast Tracking** : Nouvelle fonctionnalité d'optimisation des performances qui ajuste dynamiquement le sous-échantillonnage de suivi YOLO en fonction du framerate (FPS) de la vidéo. Cible ~5 inférences par seconde pour réduire drastiquement la charge CPU sur les gros fichiers 60fps/120fps. Activé par défaut avec le mode "Let me handle it".
- **Nouvelles stratégies AI Moments** : Ajout des stratégies `Emotion` (focus sur les gros plans statiques hyper-centrés pour les dialogues intenses) et `Epic` (mouvement cinématique à fort contraste).
- **Dédoublonnage NMS par Signature Visuelle** : AI Moments calcule désormais une empreinte visuelle active des scènes extraites. Les scènes extrêmement similaires sont supprimées pour garantir une grande diversité visuelle (particulièrement critique pour la stratégie `Emotion` qui favorise les plans fixes).
- **Biais de centrage YOLO** : Ajout d'un multiplicateur de distance dynamique aux scores de détection YOLO pour privilégier lourdement les sujets centrés dans l'image par rapport aux personnages secondaires en bordure.
- Infobulles exhaustives pour tous les paramètres de l'interface utilisateur dans Conversion Settings et Advanced Settings.
- Verrouillage visuel dans les Paramètres Avancés : Les sliders manuels (Zoom, X/Y Offset) et les paramètres de défilement (Scroll) sont automatiquement grisés et désactivés lorsque l'Auto Action est activée.

### Corrigé
- **Cadrage du visage YOLO & Coupe au niveau de la tête** : Correction d'un bug critique dans `talking_closeup` où le tracker appliquait une chute verticale de 25% codée en dur, coupant les têtes. Il respecte désormais correctement le `face_head_frac` configuré (0.40 pour les détections de personnes standard) garantissant que les yeux restent parfaitement alignés dans le tiers supérieur de l'image.
- **Interface du panneau AI Moments** : Correction de la disposition de la grille responsive et du chevauchement des curseurs lors de l'activation de la stratégie 'Custom'.
- **Scoring AI Moments** : Restauration de l'intégration complète des sliders de l'interface (`w_action`, `w_character`, `w_epic`, `w_dmd`, `w_loopable`). Le moteur construit dynamiquement sa stratégie de score (`ScoringStrategy`) pour correspondre aux paramètres de l'utilisateur, ce qui permet de pénaliser explicitement les textes/génériques.

### Refactorisé
- `PreviewPanel` entièrement restructuré dans une architecture MVC modulaire :
  - `PreviewPanel` : Agit en tant que conteneur de disposition global.
  - `PreviewPlayer` : Gère le chargement des médias, le cache, et le rendu du simulateur LED Matrix.
  - `PreviewControls` : Isole tous les widgets de l'interface, boutons et barres de progression.

### Tests & Stabilité
- **✅ 100% de réussite aux tests** : Résolution de tous les crashs de la suite de tests (notamment le `SIGABRT` macOS causé par la concurrence entre Tkinter et OpenCV) grâce à un mocking complet de Tkinter dans `conftest.py`.
- **✅ 53% de Couverture de code** : Vérification que la logique du pipeline central et de l'auto-action est couverte, avec 455 tests passant avec succès au total.

### Modifié
- **🚀 Restauration du Multithreading Massif** : La conversion de masse (batch processing) utilise de nouveau un pool de workers (`concurrent.futures.ThreadPoolExecutor`), réduisant massivement le temps de traitement pour les gros répertoires.
- **🚀 Allocation Intelligente des Cœurs (Auto-Workers)** : Par défaut, l'application analyse désormais votre processeur et réserve une marge de sécurité (`max(1, min(16, os.cpu_count() // 2))`) pour empêcher le PC de figer pendant les lourdes conversions.
- **🚀 Optimisation de l'UX des conversions parallèles** : Résolution d'un problème d'affichage où les conversions en parallèle (dossier ou liste) semblaient s'exécuter de manière séquentielle, car le prétraitement OpenCV/YOLO s'exécutait en arrière-plan sans retour visuel. Ajout de rapports de progression image par image via un callback dans `preprocess_video_for_dmd` et correction d'une incohérence de signature dans `ConversionController`.
- **🚀 Correction du profil `FIGHTING_2D`** : Restauration de `fighting_2d` avec l'activation de `platformer_mode=True` pour éliminer le bug d'ancrage de la caméra. Les jeux de combat restent désormais cloués au sol comme les jeux de plateforme.
- **🚀 Résolution du bug de ciblage de plateforme** : Le profil `platformer` ignore désormais les blocs flottants (fausses détections géantes), tandis que le profil `fighting_2d` décale naturellement la caméra vers le haut pour garantir que la tête des personnages géants reste visible. La matrice de scoring différencie désormais parfaitement les deux genres.
- **🚀 Protection contre les faux plafonds** : YOLO ne peut plus confondre les blocs du plafond avec le joueur. Le détecteur rejette désormais les détections dans les 40% supérieurs de l'écran lors de l'initialisation du sol, et ignore les sauts verticaux impossibles (>50% de l'écran).
- **🚀 Faux positifs `WIDE_SHOT` corrigés** : Les jeux avec une caméra de suivi parfaite (variance quasi-nulle) ne sont plus pénalisés et pris à tort pour des plans larges cinématiques ou des menus statiques.
- **🚀 Parité Globale des Logs** : Intégration d'un système de log unifié via `EventBus` qui réplique parfaitement les logs terminaux dans l'UI `LogConsole` (y compris les décisions internes de l'Auto-Action) en temps réel.
- **🚀 Cache des Décisions (Bypass)** : L'application récupère désormais correctement le fichier `_decision.json` préexistant lors du bypass d'une vidéo déjà traitée, affichant la matrice de décision dans la console sans avoir besoin de relancer l'inférence YOLO.
- **🚀 UI Log Console Améliorée** : La console de log intégrée dans l'interface est désormais 3 fois plus grande par défaut (hauteur augmentée de 90px à 250px) pour une meilleure lisibilité.
- **🚀 Correction Zoom LED (Simulateur)** : Résolution d'un saut de taille ("zoom in") indésirable sur la prévisualisation vidéo lors de l'activation/désactivation du mode LED Simulator.
- **🚀 Bug de Performance AI Moments (YOLO)** : Correction d'une régression du moteur Scoring V2 où le détecteur YOLO était exécuté sur toutes les frames même lorsque l'option "Character" était désactivée, ralentissant l'extraction. La vitesse a été restaurée x10.
- **🚀 AI Moments Progress Bar** : Ajout d'une barre de progression ASCII (`[█████████-------] 50%`) propre dans les logs de l'UI pour suivre l'extraction temporelle tous les 5% sans spammer la console.
- **🚀 Protection Crash Tkinter (AI Moments)** : Sécurisation de la mise à jour de la progression asynchrone pour éviter un crash `_tkinter.TclError` si l'utilisateur ferme la popup AI Moments en cours de route.

## [7.1.0] - Architecture & Performances (V7)
- **🚀 Architecture Refactorisée (MVC)** : Découpage complet du monolithe `preview_panel.py` vers un modèle MVC propre avec `main_panel.py` et des contrôleurs dédiés (`SourceController`, `AutoController`, `DmdController`). Cela améliore la maintenance sans impacter l'expérience utilisateur.
- **🚀 Threads ONNX Dynamiques** : Les threads YOLO s'adaptent désormais au contexte ! L'allocation passe instantanément à 2 threads pour les batchs (pour éviter la saturation du CPU) et à 8 threads pour l'Auto Action autonome ou les AI Moments, offrant un gain de temps massif.
- **🚀 Scoreboard Visuel AI Moments** : Amélioration des logs terminaux d'AI Moments avec des métriques détaillées, des moyennes de frames, de la stabilité, du jitter, le tout dans un format tabulaire clair.
- **🚀 Universal FFmpegPipeReader** : Remplacement de toutes les instances bloquantes de `cv2.VideoCapture` par le nouveau `FFmpegPipeReader` accéléré matériellement. Cela supprime tous les freezes sur l'ensemble de l'application (Batch, Auto Tracking, UI Previews).
- **🚀 Accélération Matérielle** : Détection et intégration automatique des encodeurs matériels (`h264_videotoolbox` pour macOS Apple Silicon, `h264_nvenc` pour NVIDIA, `h264_qsv` pour Intel) via `hardware_accel.py`, améliorant drastiquement les vitesses d'encodage H.264.
- **🚀 Correction Crash OpenCV (macOS)** : Résolution d'un crash critique `SIGABRT`/`SIGSEGV` lors de l'utilisation de `cv2.VideoCapture` avec de multiples threads (8 workers) en implémentant un Monkey Patch `SafeVideoCapture` avec un verrouillage global (`threading.Lock`).
- **🚀 Épuisement des Threads ONNX** : Limitation globale du nombre de threads utilisés par `onnxruntime` (`intra_op_num_threads=2`, `inter_op_num_threads=1`) pour éviter l'épuisement du CPU et les freezes système en mode batch "Convert All".
- **🚀 Previews UI Instantanées** : Élimination complète du gel de la boucle principale Tkinter lors du redimensionnement de l'interface graphique en passant de l'algorithme `Image.LANCZOS` à `Image.BILINEAR`.
- **🚀 Génération de Previews Chaînée** : Correction d'un bug où cliquer sur un fichier lançait l'analyse Auto-Action YOLO deux fois simultanément. La vue DMD attend désormais intelligemment que la vue Auto-Action ait terminé de générer son cache `action_pre.mp4` pour contourner totalement YOLO.
- **🚀 Previews Limitées dans le Temps** : Imposition d'un plafond strict de 10 secondes maximum pour la génération des previews Auto-Action et DMD. Sélectionner une longue vidéo ne fige plus l'application en traitant des milliers d'images inutilement.
- **🚀 Déblocage des Paramètres "Let me handle it"** : Les paramètres purement esthétiques ("Intro panoramic", "ROI padding", "Background Subtraction") ont été libérés du verrouillage automatique intelligent. L'option "Intro panoramic" est fixée à 0.0s par défaut.
- **🚀 Identification des Workers (Logs)** : Ajout d'étiquettes de préfixe de thread (`[W1]`, `[W2]`, etc.) via `WorkerFormatter` dans les logs UI pour suivre facilement les conversions concurrentes, et suppression du filtre de déduplication.
- **🚀 Correction KeyError (Scènes Dynamiques)** : Correction d'une erreur dans `AiMomentsScorer` où les transitions dynamiques de scène échouaient à injecter correctement le nom du profil de la scène, causant des exceptions de clés `None`.
- **🚀 Correction de la classification des gros plans Anime** : Les gros plans animés et dynamiques (comme dans `visage_anime_1.gif`) étaient incorrectement classés en `TOP_DOWN_ISOMETRIC`. Nous avons introduit un sol effectif (`effective_floor_in_lower`) pour éviter que les sujets géants ne déclenchent de fausses pénalités de sol, assoupli les critères d'aspect ratio pour les très grands sujets gros plans, et pénalisé inconditionnellement `TOP_DOWN_ISOMETRIC` lorsque le sujet occupe plus de 30% de l'image.
- **🚀 Résolution du crash UnboundLocalError de repli** : Correction d'une exception lors du scan de vidéos sans aucune détection, causée par l'utilisation de la variable `_auto_scene` avant sa définition.
- **🚀 Découplage des importations circulaires** : Importation paresseuse (lazy import) de `available_detectors` dans le fichier `src/engine/auto_action/__init__.py` pour permettre le lancement isolé de tests unitaires sur des modules précis sans erreurs de dépendances circulaires.
- **🚀 Correction de la Dérive Letterbox** : Intégration des limites de rognage de la letterbox directement dans les propriétés de la fenêtre de suivi du moteur de tracking, empêchant la caméra de dériver dans les bandes noires (résolvant la coupure des yeux sur des personnages comme Doc/Marty dans Retour vers le Futur).
- **🚀 Bouton de Mode de Contenu Toujours Actif** : Le menu déroulant du "Mode de contenu" reste désormais utilisable même lorsque le Smart Color Boost (mode IA auto-colorimétrie) ou "Laisse-moi gérer ça" (Let me handle it) est activé. Cela permet à l'utilisateur de spécifier le genre du contenu (par exemple, anime) pour adapter le recadrage automatique des visages, tout en bénéficiant de l'optimisation colorimétrique automatique.
- **🏗️ Typage Strict** : Remplacement des tuples primitifs par `NamedTuple` (`CamRect`, `BoundingBox`) pour éviter les erreurs d'indexation.
- **🏗️ Composition UI** : Suppression des Mixins (anti-pattern God Object) au profit d'une Composition stricte des panneaux graphiques.
- **⚡ Pipeline E/S Asynchrone** : Refonte de `preprocess_video_for_dmd` utilisant des `queue.Queue` Producteur/Consommateur, parallélisant OpenCV, YOLO, et FFmpeg dans des threads séparés.
- **🧠 FPS Configurable (IA)** : La résolution temporelle du scoring dans `ai_moments.py` n'est plus fixée à 2.0 FPS, grâce au nouveau paramètre configurable `analyze_fps`.

## Nouveautés de la v7.0.0
- **🧠 Moteur Scoring V2** : Une réécriture complète du système de score mathématique. AI Moments évalue désormais les signaux temporels purs (Contraste, Entropie, Densité des contours, Mouvement) séparément de la composition spatiale (Lisibilité, Encombrement), puis applique des poids stratégiques dynamiques (`Action`, `Balanced`, `Character`). Cela améliore massivement la fiabilité des moments extraits.
- **🔬 Lanceur A/B Testing** : Ajout d'une interface CLI dédiée `ab_runner.py` et d'un panneau UI A/B Testing pour comparer directement le Scoring V1 et le Scoring V2 sur des dossiers vidéo complets. Génère des rapports Markdown détaillés.
- **👁️ Cadrage Cinématique Règle des Tiers** : Affinement des mathématiques du tracker Auto Action pour les gros plans. Il ignore désormais les 25% supérieurs de la boîte de détection (cheveux/front) et cible spécifiquement les 35% suivants (visage). Nous avons également restauré la limite de sécurité verticale (`cy = min(cy, y + 0.25 * crop_h)`) dans le constructeur de caméra, empêchant le cadrage de descendre sous le regard et de commencer au niveau du nez, garantissant un cadrage optimal sur les matrices d'affichage ultra-courtes en 4:1.
- **🏗️ Architecture Pipeline du Tracker** : La méthode monolithique `TrackingEngine.process_frame()` a été entièrement refondue vers un modèle Pipeline (Chaîne de Responsabilité) parfaitement découplé. Elle exploite 12 étapes modulaires indépendantes (`DetectionStage`, `FaceClippingStage`, `LookAheadStage`, etc.) interconnectées par un contexte fortement typé (`FrameTrackingContext`).
- **📝 Balises de Log Dynamiques** : Le moteur émet maintenant des balises de log `[DYNAMIC]` en temps réel, permettant aux utilisateurs de surveiller les coupes de caméra et les transitions de profil de la Matrice de Score Continue directement dans le panneau de logs de l'interface.

## Nouveautés de la v6.3.0
- **📊 Matrice de Score Continue** : La détection de scène (Auto Action) ne repose plus sur un arbre en cascade rigide. Elle utilise désormais une matrice de score dynamique et continue pour identifier le profil de caméra optimal (ex: Platformer, Talking Closeup, Action). Le tableau des scores est désormais entièrement visible dans les logs de l'interface.
- **🛡️ Détecteur de Secours Auto (Person → Hybrid)** : Lors du suivi de contenus mixtes, si le détecteur principal `person` échoue sur un très gros-plan ou un sujet non-humain, le moteur peut désormais basculer instantanément sur le détecteur `hybrid` en plein milieu d'une scène ou lors du pré-scan, garantissant un suivi cinématique parfait sans jamais abandonner.
- **🎯 Correction Matrice `FIGHTING_2D`** : Correction d'un problème où la matrice de score favorisait trop lourdement le préréglage `fighting_2d` pour les scènes de films où un personnage de taille normale se déplace horizontalement, au lieu de choisir `action_moving` ou `full_body_tall`.
- **🏷️ Logs Sémantiques de Colorimétrie** : Smart Color Boost ajoute maintenant des tags sémantiques directement dans les logs de l'interface (ex: `[Dark + Low Contrast]`, `[Vivid]`) pour vous indiquer exactement comment l'IA perçoit votre vidéo.
- **🛡️ Suppression Stderr Thread-Safe** : Correction d'un bug de concurrence critique où de multiples conversions parallèles redirigeaient définitivement la sortie terminal de l'application vers `/dev/null`. La suppression du `stderr` C-level est désormais parfaitement protégée par un `threading.Lock`.
- **📝 Interception des Logs UI** : Les appels `logger.info()` du moteur (qui contournaient l'UI et s'imprimaient directement dans le terminal) ont été consolidés dans le payload final de conversion. Cela garantit que tous les raisonnements et matrices de scores d'Auto Action apparaissent parfaitement dans le panneau de logs de l'application.
- **✂️ Correction de l'Amputation du Corps** : Correction d'un bug critique dans `analysis.py` où le pré-recadreur tronquait artificiellement la boîte de détection aux 28% supérieurs pour signaler le mode face-priority. L'optimiseur intelligent a mal interprété cette fausse boîte comme les vraies limites du sujet et a définitivement recadré le corps entier avant même le début du suivi. Le pré-recadreur préserve désormais la boîte complète, laissant le zoom dynamique au moteur de suivi.
- **🔗 Correction d'Injection du Profil** : Correction de la cause racine du zoom excessif sur les cheveux. `analyzer.py` n'injectait jamais le `scene_profile` détecté dans l'instance `AutoActionConfig` passée au moteur de tracking. À cause de ce lien manquant, le tracker ne pouvait pas accéder aux offsets personnalisés et retombait sur ses valeurs par défaut (10% de hauteur corporelle). L'analyseur copie désormais explicitement `scene_profile` dans la configuration, reliant correctement l'analyse au suivi.
- **⚔️ Correction de la Décapitation en Combat** : Correction d'un bug où les scènes de combat anime (`combat_anime.gif`) étaient mal classées en `TALKING_CLOSEUP`. Le classificateur prenait la très large boîte englobante (couvrant les deux combattants) pour un grand visage unique. Cela forçait le mode de suivi `closeup`, qui coupait brutalement les 25% supérieurs de l'image (les prenant pour des cheveux). Ajout d'une pénalité dans `scene_types.py` pour que les très larges ratios d'aspect (`< 0.85`) ne déclenchent plus ce mode, permettant le repli vers `FIGHTING_2D` ou `PLATFORMER` qui encadrent tout le corps.

## Nouveautés de la v6.1.0
- **🎯 Correction détection visage en gros plan** : Le tracker auto-action identifie désormais correctement les gros plans (`roi_h > 40 % de la hauteur de frame`) et ignore les 25 % supérieurs de la bounding-box (cheveux) pour verrouiller la région des yeux — élimine la dérive de caméra sur contenu anime.
- **📸 Correction caméra face-priority** : Corrige un bug de calcul dans `face_priority_mode` (camera.py) où `cy` était placé ~300 px sous le visage (utilisation de la hauteur de crop au lieu de la hauteur de la ROI). La caméra reste maintenant verrouillée sur la région des yeux.
- **🔇 Suppression des messages C-level stderr** : Les messages OpenCV `[mp3float @ ...] Header missing` (qui contournent le logging Python et écrivent directement sur le file-descriptor 2) sont désormais réduits au silence via un gestionnaire de contexte `_quiet_c_stderr()` utilisant `os.dup2`.
- **📐 Corrections de mise en page UI** : La preview DMD n'écrase plus les previews Source/Auto (suppression du `weight=1` sur la mauvaise ligne). Le panneau de log ne cache plus les boutons Convert et Generate AI Moment.
- **🚌 Découplage EventBus** : Les événements `FILES_ADDED_TO_QUEUE`, `PREVIEW_SOURCE_CHANGED` et `PREVIEW_REFRESH_REQUESTED` découplent maintenant complètement AI Moments → Panneau gauche et Panneau central → Panneau preview.
- **🔤 Nettoyage du code** : Tous les commentaires du code source traduits du français vers l'anglais.
- **🧪 Couverture de tests étendue** : Nouveaux fichiers de tests — `test_tracker_closeup.py` (8 tests), `test_camera.py` (18 tests, réécriture complète), `test_event_bus_integration.py` (13 tests) — couvrant chaque bug corrigé dans cette version.

## Nouveautés de la v6.0.0
- **🤖 AI Iconic Moments** : Un tout nouvel onglet dédié pour analyser automatiquement des vidéos entières et extraire les meilleurs "moments" en utilisant des critères avancés (Action, Cuts épiques, Présence de personnages, Bouclage parfait, et Visibilité DMD). Il offre même un bouton magique pour envoyer instantanément le moment découvert vers le Convertisseur ! [Lisez le guide complet ici.](AI_MOMENTS_FR.md)
- **🎬 Studio AI Moments & Extraction CLI** : Mise à jour majeure du moteur AI Moments. Intégration d'une Timeline Studio interactive avec points IN/OUT et lecture en boucle. Parité totale avec la CLI grâce au flag `--ai-moments`.
- **🪄 Magie du Texte (Text Overlay)** : Ajout du support complet des superpositions de texte (Polices, Styles, Arrière-plan) avec des animations intégrées (`blink`, `scroll_left`, `scroll_up`) directement dans l'interface graphique.

## Nouveautés de la v5.1.0
- **🧩 Modularité Générique Étendue** : L'architecture modulaire de l'application (interfaces pour le Convertisseur, Tracker, Détecteur) s'étend désormais au moteur de recherche de GIFs. Une interface générique `ISearchEngine` orchestre DuckDuckGo, Tenor, et Giphy de façon transparente sans duplication de code, garantissant une réutilisabilité et extensibilité maximales pour l'UI et les scripts utilitaires.

## Nouveautés de la v5.0.0
- **🏗️ Refonte Architecturale** : Séparation des scripts monolithiques en un paquet `src/` modulaire (`auto_action`, `converter`, `ui`) pour faciliter le débogage et la maintenance.
- **🤖 Let me handle it** : Implémentation du système de score de visibilité pour un cadrage optimal.
- **👁️ DMD Quality Scoring & Gestion Intelligente** : L'interface sépare désormais les fichiers en attente des fichiers convertis. Chaque GIF généré reçoit un Score de Qualité (0-100%). Utilisez l'**Assistant de Nettoyage (Cleanup Assistant)** pour supprimer instantanément les mauvaises conversions !

## Nouveautés de la v4.0.0
- **🏗️ UI et Moteur Modulaires** : Refonte de l'interface graphique utilisant des Mixins à héritage multiple pour un code plus propre.
- **🎥 Suivi Fluide** : Correction des tremblements de caméra en lissant les sauts d'anticipation et en préservant le suivi X/Y lorsque le score de visibilité échoue.

## Nouveautés de la v3.1.0
- **🔍 Recherche de GIFs Étendue** : Augmentation de la limite de quantité de recherche de GIFs à 300.
- **🔄 Actualisation des Dossiers** : Ajout de la fonctionnalité de rafraîchissement des dossiers pour réanalyser et mettre à jour les fichiers dans l'UI sans redémarrer.

## Nouveautés de la v3.0.0
- **🌐 Recherche de GIFs Intégrée** : Introduction de la recherche pour télécharger des GIFs depuis DuckDuckGo, Tenor et Giphy directement depuis l'interface.
- **🚥 Simulation LED** : Ajout de la simulation de pixels LED pour la prévisualisation DMD, avec option pour voir exactement le rendu sur le matériel.

## Nouveautés de la v2.1.0
- **📐 Recadrage Avancé** : Ajout des fonctionnalités de recadrage automatique pour les limites supérieures et inférieures de la caméra d'action.
- **⚙️ Configuration Par-GIF** : Implémentation de la configuration indépendante par fichier dans la liste de traitement par lots.

## Nouveautés de la v2.0.0
- **🪄 Magie du Texte** : Ajout du support pour la superposition de texte directement lors de la conversion GIF.
- **🎨 Smart Color Boost** : Implémentation du Smart Color Boost pour l'analyse colorimétrique gérée par l'IA, améliorant considérablement les scènes sombres.
- **👤 Soustraction d'Arrière-plan** : Ajout du support pour supprimer les arrière-plans.

## Nouveautés de la v1.0.0
- **🚀 Lancement Initial** : Moteur de conversion de base, interface graphique, profils de colorimétrie HUB75, défilement ping-pong, et protections anti-transparence.
