# DMD GIF Converter — Changelog

## [8.0.20] - 2026-12-12 (Headless Pixel-Perfect LED Marquee Renderer & CLI `--marquee` Mode)
### Added & Improved
- **Headless Multi-Resolution LED Marquee Conversion Engine (`marquee_renderer.py`, `api.py`, `dmd_gif_converter/__init__.py`)**: Centralizes all pixel-perfect LED marquee conversion (`16..512` W × H, YOKO & TATE) in `dmd_gif_converter` via `DmdMediaProcessor.process_marquee()`, `render_marquee_bytes()`, `render_marquee_file()`, `choose_auto_marquee_mode()`, and `is_valid_marquee_binary()` — including hard alpha decontamination onto `#000000`, dark-ink-on-transparent SVG rescue, smart edge flood-fill light-background removal, LED unsharp/saturation/contrast polish, non-interlaced `.png` export, and global-palette scrolling `.gif` export strictly reserved for genuine portrait posters (`aspect < 0.90`, or `< 1.05` for poster fallbacks) and ultra-wide ribbons (`> panel_aspect * 1.65`).
- **CLI-First `--marquee` Mode (`cli.py`)**: Added `--marquee`, `--marquee-out`, `--marquee-width`, `--marquee-height`, and `--marquee-strategy` flags for single-command marquee conversion from any terminal.

## [8.0.19] - 2026-11-25 (Autonomous TV-Range Pillarbox, Hardware Overscan Blanking & Horizontal Camera Lock)
### Fixed & Improved
- **TV-Range, Watermarked & Thin Hardware Overscan Pillarbox Detection (`analysis.py`, `analyzer.py`)**: Replaces the single-pixel `gray > 15` threshold with a 256-column luma/chroma profile (`_measure_frame_pillarbox_bounds`) and temporal geometric wall lock (`_resolve_pillarbox_margins`) evaluated before `_is_dark_frame`, cleanly stripping BT.601/BT.709 limited-range black bars (`Y=16..28`), corner-watermarked pillarboxes, and thin console hardware blanking strips (`>= 1.2%`, e.g. NES/SMS `8 px` left blanking) while protecting dark-blue/night/starfield gameplay interiors and preserving margins even when initial ROI scan has zero detections.
- **Strict Horizontal Effective Bounds Across Detection, Camera Pan & Crop (`analyzer.py`, `tracker.py`, `camera.py`)**: Applies inward integer rounding (`ceil`/`floor`) on `effective_frame_left`/`effective_frame_w`, restricts `DetectionStage` slices to the active horizontal playfield, enforces horizontal clamping in `CameraBuilderStage`, and prevents 1-pixel float-rounding edge seams in `_crop_frame` so side borders never appear or move during camera pans.

## [8.0.18] - 2026-11-25 (Global 2D Sprite Tracking, Anti-Hijack Lock & Autonomous Platformer Detection)
### Fixed & Improved
- **Global Compact-Sprite Detection, 2D Continuity & Anti-Hijack Lock (`detector.py`, `tracker.py`)**: Generalizes compact 8/16-bit sprite detection (`< 1.5%` screen area), 2D `(expected_cx, expected_cy)` trajectory continuity, established hero scale `expected_h` projectile/bubble demotion (`< 48%` hero height), chromatic sprite salience, and target-switch probation (`ValidationStage`) across **all** non-portrait action/sprite scenes (`is_sprite_action_mode`, covering platformers, aquatic/free-2D games, top-down titles, and shoot 'em ups) while keeping `_FloorEstimator` ground-anchoring specific to `platformer_mode`.
- **Global Camera-Scroll Motion Compensation & `10 Hz` + NCC Patch Tracking (`detector.py`, `tracker.py`)**: Enables Hanning-windowed `cv2.phaseCorrelate` scroll compensation (`_build_scroll_compensated_mask`) and `~10 Hz` fast tracking with `< 0.25 ms` subsampled local NCC sprite patch tracking across all active sprite scenes so side-scrolling, vertically scrolling, and underwater sprites stay isolated from scrolling pipes, clouds, coral reefs, and walls.
- **Autonomous Multi-Tier `platformer_mode` Detection & Progressive Vertical Pursuit (`analysis.py`, `camera.py`, `tracker.py`, `pipeline.py`)**: Enhances `_smart_auto_crop_decision` with 75th-percentile lower-playfield floor detection so multi-tier jumping platformers activate `platformer_mode` 100% autonomously (`scene_type=""`), adds 80th-percentile lower-envelope adaptation to `_FloorEstimator` on chain-jumps, shortens sprite `roi_history` to `~0.22s`, and applies continuous top/bottom edge urgency + `_smooth_platformer_camera` without impacting portrait/dialogue scenes (`face_priority_mode=True`).

## [8.0.17] - 2026-11-23 (Automatic Static Poster & Marquee Panorama Scroll in UI / CLI)
### Added & Fixed
- **Automatic Static-Image Detection & Resolution-Aware Panorama Scroll (`core.py`, `batch_orchestrator.py`, `api.py`)**: Dropping static images (`.png`, `.jpg`, `.jpeg`, `.webp`, `.bmp`, `.tif`, `.tiff`, and single-frame `.gif` files) into the UI or CLI with **"Let Me Handle It"** (or **Auto-Action**) now automatically bypasses 1-frame YOLOv8 video tracking and routes directly to zero-black-bar resolution-aware panorama scrolling (`top-to-bottom` on horizontal YOKO panels such as `128×32` / `128×64` / `256×64`, `left-to-right` on vertical TATE panels such as `64×128` / `32×128`, with `0%` top/bottom crop, EXIF rotation normalization, RGBA/palette transparency compositing onto `#000000` black, and `-loop 1` FFmpeg `image2` looping for multi-frame JPEG/PNG/WebP output).
- **UI Poster Import & Live Preview Polish (`left_panel.py`, `preview_player.py`)**: Added static image formats (`PNG`, `JPG`, `WEBP`, `BMP`, `TIFF`) and `🖼` icons to the UI file importer, replaced FFmpeg frame extraction with instant Pillow decoding for static source previews without 1-second black-frame blinking, hid video trim sliders on static images, and added a dedicated `"🖼️ Poster Panorama"` status card in the middle preview panel chaining directly into the live scrolling DMD simulation.

## [8.0.16] - 2026-11-21 (Standalone Zero-Dependency Desktop UI Bundles for Windows & macOS)
### Added
- **Out-of-the-Box Windows `.exe` & macOS `.dmg` Releases (`release.yml`, `build_desktop_ui.py`)**: Automated CI/CD builds and smoke-tested standalone desktop installers (`DMD_GIF_Converter_Windows_x64.exe` and `DMD_GIF_Converter_macOS_arm64.dmg`) bundling Python, CustomTkinter, OpenCV, ONNX Runtime, YOLOv8n (`yolov8n.onnx`), pixel-art fonts, and isolated portable `ffmpeg` + `ffprobe` binaries — zero external installation required.

## [8.0.11] - 2026-10-28 (Sprite-Priority Deep-Ground Protection & Imaginary Floor Line Law)
### Fixed & Improved
- **Imaginary Floor Line Law for Tall Sprites (`camera.py`, `tracker.py`)**: Replaces per-frame head-top tracking on tall platformer & VS Fighting sprites (`standing_h > 0.79 * crop_h`) with a locked **imaginary floor line** raised up to the knees/thighs (`active_floor_y = floor_y - (standing_h - max_fit_h)`) until the character's face fits with `_PLATFORMER_HEAD_PAD_RATIO = 0.11` (~3.5 DMD px headroom) and strictly 3–4 DMD px below the active floor line (`platformer_floor_ratio = 0.90`). The imaginary floor stays steady across crouches/attacks, lifts only when high jumps cross the headroom guard, returns cleanly on landing, and re-anchors automatically onto the knees upon platform climbs or drops.
- **Sprite Priority Over Deep Ground Slabs (`FloorEstimationStage`, `ReadabilityScoreStage`, `CameraBuilderStage`, `pipeline.py`, `detector.py`)**: Clamps single-frame downward bbox bloat into deep ground shadows/tiles at `standing_h`, rejects squat underground brick pareidolia below the established floor, snaps immediately on late first sprite detections instead of crawling up from `0.80 * frame_h`, reserves `18%` headroom in shot-locked platformer zoom, accelerates upward anti-clip rescue when a sprite crowds the top border, and prevents `ReadabilityScoreStage` from freezing the camera inside high-contrast ground bricks when tracking a sprite backed by clean sky.

## [8.0.10] - 2026-10-28 (Unified Small-Sprite vs Tall-Sprite Framing & Pixel-Art Scenery Rejection)
### Added & Improved
- **Unified Continuous Small-Sprite vs Tall-Sprite Camera Law (`_build_camera_rect`, `TrackingEngine._clip_to_face_roi`, `analyzer.py`, `api.py`)**: Unifies `platformer` and `fighting_2d` under a single continuous sprite-height framing rule controlled by `sprite_height / crop_h` (and explicit `scene_type_hint` override on `DmdClipConfig`):
  - **Small & Medium Sprites (`h <= 0.84 * crop_h`)**: Preserves calm floor-locked platformer framing (`platformer_floor_ratio = 0.90`, head + feet + floor visible).
  - **Tall Sprites (`h > 0.84 * crop_h`)**: Focuses on the upper half of the character with head/face anchored near the top (`cy = (y - 0.06 * crop_h) + 0.5 * crop_h`) in both VS Fighting and tall-sprite 2D Platformers, cleanly allowing the floor line and lower legs out of frame below while preserving fast downward platform step-down recovery.
- **Pixel-Art Scenery Arch & Border Signpost Rejection (`detector.py`, `analysis.py`, `scene_types.py`)**: Enables `platformer_mode` scan heuristics in `_run_scan` for `"platformer"` and `"fighting_2d"` scenes, suppresses wide pixel-art background pareidolia (`bw_norm > 0.40` or `area_norm > 0.22`) unless near-square close-up, adds lateral border signpost suppression (`cx_norm < 0.07` or `> 0.93`, weight `0.35`), and widens `is_grounded_2d_sprite` up to `fill_ratio < 0.62` for oversized Neo-Geo / CPS fighters.

## [8.0.9] - 2026-10-28 (Zero-Intro Platformer Pipeline Shadowing Hotfix)
### Fixed
- **Zero-Intro Platformer Downward Slew Truncation (`auto_action/pipeline.py`)**: Removed a shadowed conditional local `from src.engine.auto_action.interfaces import CamRect` inside `processor_thread()` (`if intro_frames > 0:`). When `intro_duration == 0.0` (standard headless server / DMD Media Showcase mode), Python scoped `CamRect` as an uninitialized local variable inside `processor_thread()`, raising `UnboundLocalError` on the first downward platformer camera step (`> 4%` crop height) and prematurely terminating output videos after `0.2s–2.2s`. Added end-to-end regression test `test_preprocess_platformer_zero_intro_downward_drop_does_not_truncate`.

## [8.0.8] - 2026-10-28 (Responsive Downward Platform Recovery & Asymmetric Slew)
### Fixed & Improved
- **Brisk Downward Platform Step-Down (`_FloorEstimator`, `HistorySynthesisStage`)**: Added asymmetric downward step-down convergence (`_ALPHA_DROP = 0.62`, `_ALPHA_DROP_CONFIRMED = 0.80` on 2nd+ consecutive lower-platform sample while preserving isolated bottom-border spike rejection and `_ALPHA_RELEASE_JUMP = 0.01` upward hold), and flushed stale upper-platform `roi_history` entries upon confirmed downward drops (`> 8%` frame height) so synthesized ROIs track lower landings without subsampling lag.
- **Asymmetric Downward Camera Slew & Footroom Pad (`_build_camera_rect`, `CameraBuilderStage`, `pipeline.py`)**: Aligned bottom-boundary footroom tracking with `1.0 - platformer_floor_ratio`, introduced asymmetric downward vs upward platformer tripod deadzone/slew (`dead_y = 3.5%` and `max_step_y = max(8.0, 0.34 * ch)` downward vs `dead_y = 8.5%` and `max_step_y = max(2.5, 0.08 * ch)` upward), and capped outer Y smoothing to `0.30` during active downward descent.
- **Playfield Drop Detector Weighting (`_FrameDetector`)**: Softened active-floor decay specifically for sprites dropping below an elevated platform inside the valid playfield (`bottomness <= 0.94`, `0.55 + 7.5 * exp(-dist * 4.0)`) while keeping strict decay above the floor and at the bottom border (`bottomness > 0.94`).

## [8.0.7] - 2026-10-28 (Windows Frozen Bundle & Static Image Colorimetry Hardening)
### Fixed & Improved
- **Direct Static-Image Decode in Auto-Colorimetry (`colorimetry._sample_frames`)**: Decodes `.png`, `.jpg`, `.jpeg`, `.webp`, `.bmp`, and `.tiff` inputs directly via `numpy.fromfile` + `cv2.imdecode` (with `cv2.imread` fallback) instead of `cv2.VideoCapture`, eliminating OpenCV FFmpeg `Could not find decoder for codec_id=61` C++ stderr errors on Windows and supporting Unicode file paths.
- **Conditional Font Validation (`core.process_file`)**: Skips `font_path.exists()` lookup and `[TEXT  ] Font file ... not found` error logging whenever `text_overlay_enabled` is `False` or `text_content` is empty, avoiding false error logs inside PyInstaller `_internal` frozen bundles.
- **Embedded Host Log Deduplication (`quiet_terminal_log`)**: Added `quiet_terminal_log` parameter (`False` by default for standalone CLI/GUI) so embedded server hosts with structured `logging` handlers can suppress duplicate direct-stderr echoes.

## [8.0.5] - 2026-10-28 (Platformer Camera Stability & Anti-Indecision Hardening)
### Fixed & Improved
- **Fresh-Sample-Only Floor & History Updates (`FloorEstimationStage`, `HistorySynthesisStage`)**: Prevented cached subsampled YOLO/motion detections (`subsample_frames > 1` or `auto_fast_tracking`) from feeding duplicate mid-air jump samples into `_FloorEstimator` and `roi_history`, eliminating false zero-spread upper-platform stance triggers during normal jumps.
- **Calm Floor-Locked Platformer Framing (`_build_camera_rect`)**: Restored baseline `_auto` vertical framing for non-platformer scenes and locked `platformer_mode` vertical centering (`cy = cy_floor`) for all standing, walking, and jumping sprites inside the floor-anchored DMD window, intervening only when a non-explosion sprite genuinely crosses the outer window boundary.
- **Horizontal Subject Continuity & Strong Floor Preference (`_FrameDetector`)**: Added `expected_cx` horizontal continuity weighting (`1.0 + 0.90 * exp(-dx_norm * 5.0)`) and strengthened active-floor affinity (`0.05 + 8.0 * exp(-dist_to_floor * 7.5)`) across YOLOv8 and motion detectors to prevent left/right target ping-pong between the player and secondary enemies or partners.
- **Tighter Stance Window & Wider Platformer Tripod Deadzone (`_FloorEstimator`, `CameraBuilderStage`)**: Required `>= 6` fresh samples with tight foot spread (`<= 4.5%` frame height, `_ALPHA_RELEASE_JUMP = 0.01`, `_ALPHA_ATTACK = 0.24`) before upward platform re-anchoring, and widened platformer tripod hysteresis (`dead_x = 6.5%`, `dead_y = 8.5%`).

## [8.0.4] - 2026-10-28 (Platformer Stance-Aware Floor Tracking & Headroom Protection)
### Fixed & Improved
- **Stance-Aware Bidirectional Floor Estimator (`_FloorEstimator`)**: Upgraded ground tracking from a strictly downward asymmetric EMA to a stance-aware bidirectional estimator (`_ALPHA_ATTACK = 0.25`, `_ALPHA_RELEASE_JUMP = 0.04`, `_ALPHA_RELEASE_STANCE = 0.28`). Re-anchors upward onto confirmed elevated platforms (5-sample spread `<= 9%` frame height or 9 consecutive elevated samples), snaps immediately on the first real detection after initial `None` frames, and rejects isolated single-frame bottom-border scroll spikes (`rb >= 0.96 * frame_h`).
- **Platformer Floor Ratio (`platformer_floor_ratio = 0.90`)**: Raised default floor anchor from `0.80` to `0.90` (~3 px ground strip on 32 px DMDs) so thick ground slabs no longer consume vertical headroom budget or clip player heads.
- **Character Headroom & Footroom Visibility Envelope**: Enforced explicit subject headroom and footroom bounds in `_build_camera_rect` (with upper-body fallback `y + 0.45 * h` for oversized sprites and full-screen explosion/flash filtering) to guarantee sprite heads and feet stay visible across platform transitions.
- **Morphological Ground-Slab Stripping & Playfield Scoring (`_FrameDetector`)**: Added morphological opening suppression (`cv2.MORPH_OPEN`) of wide horizontal ground/HUD scroll bands (`>= 38%` frame width) on motion masks and balanced sprite-plausible playfield weighting (`0.50..0.92` and upper platforms `0.30..0.50`) across YOLOv8 and motion detectors, covered by 15 unit tests in `tests/engine/test_platformer_framing.py`.

## [8.0.3] - 2026-10-27 (Deterministic TATE/YOKO Panorama Scrolling & Zero-Bar Zoom-to-Cover)
### Added & Improved
- **Deterministic Orientation-Aware Panorama Axis (`resolve_panorama_scroll_axis`)**: Added public `resolve_panorama_scroll_axis()` helper and `scroll_direction` config (`"auto"`, `"horizontal"`, `"vertical"`). Under `"auto"`, TATE panels (`height > width`, e.g. `64×128`, `32×128`) always pan left-to-right, YOKO panels (`width > height`, e.g. `128×32`, `128×64`, `256×64`) always pan top-to-bottom, and square panels (`64×64`) select horizontal vs vertical travel from source aspect ratio.
- **Uniform Zoom-to-Cover & Zero Black Bars**: Enforced aspect-ratio-preserving 1:1 Lanczos scaling (`force_original_aspect_ratio=increase` + exact crop) with guaranteed minimum travel distance in `force_panorama_scroll` mode and perpendicular axis centering when zoomed.
- **RGBA / Palette Transparency Black Compositing**: Pre-composited RGBA, LA, and palette-transparent source images onto pure `#000000` black in `DmdMediaProcessor.process_image_panorama` prior to FFmpeg Lanczos encoding.

## [8.0.2] - 2026-10-25 (Close-Up Eyes-to-Mouth Band Calibration)
### Fixed
- **Canonical Close-Up Framing (`closeup_eye_mouth_fractions`)**: Calibrated YOLOv8 `person` close-up vertical framing onto `[0.23..0.61]*rh` (`0.42*rh` midpoint) for wide/square portraits with smooth upward scaling across bust shots (`1.0 < aspect <= 1.4`), preventing downward camera drift onto the nose, chin, and neck while preserving both eyes and mouth on 4:1 and 2:1 DMD strips.

## [8.0.1] - 2026-10-25 (Close-Up Forehead Guard & Platformer Face-Priority Isolation)
### Fixed
- **Close-Up Forehead Clipping & Platformer Guard**: Anchored close-up portrait framing (`talking_closeup` and implicit `aspect <= 1.4` close-ups) on the expressive eye-to-mouth band instead of forehead/hairline, increased lower-face crop padding (`25%`), and blocked `face_priority` activation when `platformer_mode=True`.

## [8.0.0] - 2026-10-23 (Headless Library, V3 Streaming API, High-FPS Video & Robust Tracking)
### Added
- **Headless Core & Pip Installable Library**: Full headless conversion capabilities without Tkinter/X11 dependencies for Docker, microservices, and server orchestrators.
- **Direct RGB565 Stream Generation (`DMDS`)**: Native export of multi-frame RGB565 stream binaries for HUB75 LED matrices.
- **Uncapped Duration & Frame Rates**: Support for video playback durations up to 120s and frame rates up to 60 FPS without forced 25 FPS quantization.
- **Smart Framing Stabilization**: Enhanced line-of-action and sprite-level camera centering for platformers and arcade retro games.

## [7.1.0] - 2026-06-17 (AI Moments V2, Thread Safety, UI Refactoring, Tests)
### Fixed
- **AI Moments Scoring**: Restored full UI slider integration (`w_action`, `w_character`, `w_epic`, `w_dmd`, `w_loopable`). The engine now dynamically builds its `ScoringStrategy` to match user parameters rather than using a hardcoded preset, explicitly penalizing text/credits.
- **DMD Preview Race Conditions**: Fixed a critical threading issue where rapid video switching caused background FFmpeg processes to overwrite the UI state with "Error opening input files". Replaced `threading.Thread` interruptions with generation ID tokens (`_dmd_gen_id`).
- **AI Moments Extraction Speed**: Restored instantaneous moment extraction to temporary files by properly using stream copy (`-c copy`) and fast seeking (`-ss` before `-i`).


### Added
- **Auto Fast Tracking**: A new performance optimization feature that dynamically adjusts YOLO tracking subsampling based on the input video's FPS. Targets ~5 inferences per second to drastically reduce CPU load on heavy 60fps/120fps files. Enabled by default with the "Let me handle it" mode.
- **New AI Moments Strategies**: Added `Emotion` (focusing on static, highly-centered close-ups for intense dialogue) and `Epic` (cinematic, high contrast motion) strategies.
- **Visual Signature NMS Deduplication**: AI Moments now computes an active visual fingerprint of extracted scenes. Extremely similar scenes are suppressed to ensure high visual diversity (especially critical for the `Emotion` strategy which favors static shots).
- **YOLO Center Bias**: Added a dynamic distance multiplier to YOLO detection scores to heavily prioritize subjects centered in the frame over high-confidence side-characters.
- Comprehensive tooltips (infobulles) for all UI parameters in Conversion Settings and Advanced Settings.
- Visual lock in Advanced Settings: Manual sliders (Zoom, X/Y Offset) and Scroll settings are disabled (greyed out) automatically when Auto Action is enabled.

### Fixed
- **YOLO Face Tracking & Cutoff Fix**: Fixed a critical bug in `talking_closeup` where the tracker hardcoded a 25% vertical drop, causing heads to be cut off. It now correctly respects the configured `face_head_frac` (0.40 for standard person detections) ensuring the eyes remain perfectly aligned in the top third of the frame.
- **AI Moments Panel UI**: Fixed responsive grid layout and overlapping sliders when toggling the 'Custom' strategy.
- **AI Moments Scoring**: Restored full UI slider integration (`w_action`, `w_character`, `w_epic`, `w_dmd`, `w_loopable`). The engine now dynamically builds its `ScoringStrategy` to match user parameters rather than using a hardcoded preset, explicitly penalizing text/credits.

### Refactored
- `PreviewPanel` completely refactored into a modular MVC architecture:
  - `PreviewPanel`: Acts as the orchestrator and layout container.
  - `PreviewPlayer`: Handles media loading, caching, and LED Matrix simulation rendering.
  - `PreviewControls`: Isolates all UI widgets, buttons, and sliders.

### Tested & Stabilized
- **✅ 100% Test Pass Rate**: Fixed all crashing tests (macOS `SIGABRT` caused by Tkinter/OpenCV concurrency) by implementing full Tkinter mocking in `conftest.py`.
- **✅ 53% Test Coverage**: Verified that core pipeline and auto-action logic are covered, with 455 passing tests overall.



- **🚀 Restored Massive Multithreading**: The batch conversion mode once again uses a worker pool (`concurrent.futures.ThreadPoolExecutor`), massively reducing processing time for large directories.
- **🚀 Intelligent Core Allocation (Auto-Workers)**: By default, the application now profiles your CPU and reserves a safety margin (`max(1, min(16, os.cpu_count() // 2))`) to prevent the PC from freezing during heavy conversions.
- **🚀 Hardware Acceleration**: Auto-detection and injection of hardware encoders (`h264_videotoolbox` for macOS Apple Silicon, `h264_nvenc` for NVIDIA, `h264_qsv` for Intel) via `hardware_accel.py`, drastically improving H.264 encoding speeds.
- **🚀 Fixed OpenCV macOS Crash**: Resolved a critical `SIGABRT`/`SIGSEGV` crash when using `cv2.VideoCapture` with multiple threads (8 workers) by implementing a `SafeVideoCapture` monkey patch with global `threading.Lock`.
- **🚀 ONNX Threading Exhaustion**: Capped the global number of threads used by `onnxruntime` (`intra_op_num_threads=2`, `inter_op_num_threads=1`) to prevent CPU starvation and system freezes during "Convert All" batch mode.
- **🚀 Instant UI Previews**: Completely eliminated Tkinter mainloop freezing during preview resizing by switching from `Image.LANCZOS` to `Image.BILINEAR`.
- **🚀 Chained Preview Generation**: Fixed a bug where clicking a file launched the YOLO auto-action analysis twice simultaneously. The DMD preview now intelligently waits for the Auto-Action preview to finish its `action_pre.mp4` cache and bypasses YOLO entirely.
- **🚀 Bounded Preview Times**: Enforced a strict 10-second maximum cap on Auto-Action and DMD preview generations. Selecting a long video no longer freezes the application by processing thousands of frames needlessly.
- **🚀 "Let me handle it" UI Overrides**: Liberated aesthetic parameters ("Intro panoramic", "ROI padding", "Background Subtraction") from the automatic smart lock. Set "Intro panoramic" default to 0.0s.
- **🚀 Worker Logs Identification**: Added thread prefix tags (`[W1]`, `[W2]`, etc.) via `WorkerFormatter` in the UI logs to easily track concurrent conversions, and removed the deduplication filter.
- **🚀 Fixed Dynamic Scene KeyError**: Fixed an error in `AiMomentsScorer` where dynamic scene transitions failed to inject the scene profile name correctly, causing `None` key exceptions.
- **🚀 Refactored Architecture (MVC)**: Completely broke down the massive `preview_panel.py` monolith into a clean MVC pattern using `main_panel.py` and dedicated controllers (`SourceController`, `AutoController`, `DmdController`). This improves maintainability without altering the user experience.
- **🚀 Dynamic ONNX Threading**: YOLO threading is now context-aware! Thread allocation instantly switches between 2 threads for batch processing (to prevent system starvation) and 8 threads for standalone Auto Action or AI Moments, providing a massive speed boost during individual extraction.
- **🚀 AI Moments Visual Scoreboard**: Enhanced AI Moments terminal logging with detailed metrics, frame averages, stability, jitter, and a clean tabular format.
- **🚀 Universal FFmpegPipeReader**: Replaced all remaining instances of the blocking `cv2.VideoCapture` with the new hardware-accelerated `FFmpegPipeReader`. This eliminates freezing across the entire application (Batch, Auto Tracking, UI Previews).

- **🚀 Fixed Parallel Conversion UX**: Resolved a visualization bottleneck where parallel folder/queue conversions appeared to execute sequentially because the heavy OpenCV/YOLO video preprocessing ran silently without emitting progress reports. Added progressive frame-by-frame callback updates to `preprocess_video_for_dmd` and fixed a keyword parameter signature mismatch in `ConversionController`.
- **🚀 Fixed Anime Close-up Classification**: Falsely classified anime and close-up action scenes (like `visage_anime_1.gif`) as `TOP_DOWN_ISOMETRIC`. We introduced an `effective_floor_in_lower` concept so massive subjects don't trigger "floor found" penalties, relaxed the closeup aspect ratio guard for very large subjects, and unconditionally penalized `TOP_DOWN_ISOMETRIC` when the subject occupies more than 30% of the frame.
- **🚀 Fixed Fallback UnboundLocalError**: Fixed a crash where the `_auto_scene` variable was used before definition if the scan detected no targets.
- **🚀 Decoupled Circular Imports**: Exposed `available_detectors` lazily in `src/engine/auto_action/__init__.py` to allow direct, isolated test execution of individual modules without circular package dependency errors.
- **🚀 Fixed Letterbox Drifting**: Integrated active letterbox cropping boundaries directly into the tracking engine's frame window properties, preventing the camera from panning into black bars (resolving the eye cutoff on characters like Doc/Marty in Back to the Future).
- **🚀 Kept Content Mode Menu Enabled**: The "Content mode" dropdown remains enabled when "Smart Color Boost" / "Let me handle it" is active, allowing users to specify the content genre (e.g. anime) for the auto-action framing engine while keeping color parameters fully automatic.
- **🚀 Fixed `FIGHTING_2D` Scene Profile**: Restored `fighting_2d` and added `platformer_mode=True` to eliminate the flooring bug that previously caused fighting games to lose the floor. 
- **🚀 Fixed Platformer Flooring Bug**: The `platformer` profile now explicitly ignores floating blocks (which falsely created huge bounding boxes), while the `fighting_2d` profile natively shifts the camera up to protect huge character heads. The two genres are now perfectly differentiated in the scoring matrix.
- **🚀 Fixed Ceiling Pareidolia**: YOLO's tendency to mistake ceiling blocks for players in platformers is now blocked. The detector actively rejects tracking boxes in the upper 40% of the screen when establishing an initial floor, and rejects sudden 50% vertical jumps when a floor is already established.
- **🚀 `WIDE_SHOT` false positives fixed**: Games with a perfect tracking camera (near-zero variance) are no longer penalized and mistakenly taken for cinematic wide shots or static menus.
- **🚀 Global Logs Parity**: Integrated a unified logging system via `EventBus` that perfectly replicates terminal logs in the UI `LogConsole` (including internal Auto-Action decisions) in real-time.
- **🚀 Decision Cache (Bypass)**: The application now correctly retrieves the pre-existing `_decision.json` file when bypassing an already processed video, displaying the decision matrix in the console without needing to rerun YOLO inference.
- **🚀 Improved UI Log Console**: The built-in log console is now 3x larger by default (height increased from 90px to 250px) for better readability.
- **🚀 LED Simulator Zoom Fix**: Resolved an unwanted "zoom in" size jump on the video preview when toggling the LED Simulator mode.
- **🚀 AI Moments Performance Bug (YOLO)**: Fixed a V2 Scoring Engine regression where the YOLO detector was executed on all frames even when the "Character" option was disabled, slowing down extraction. Speed restored x10.
- **🚀 AI Moments Progress Bar**: Added a clean ASCII progress bar (`[█████████-------] 50%`) in the UI logs to track time extraction every 5% without spamming the console.
- **🚀 Tkinter Crash Protection (AI Moments)**: Secured the async progress update to prevent a `_tkinter.TclError` crash if the user closes the AI Moments popup while background extraction is running.
- **🏗️ Strict Type Safety**: Replaced primitive tuples with `NamedTuple` (`CamRect`, `BoundingBox`) to prevent cognitive errors with index positional access.
- **🏗️ Component Composition**: Fully removed UI Mixins (God Object anti-pattern) in favor of strict Composition across all interface panels.
- **⚡ Async I/O Pipeline**: Overhauled the `preprocess_video_for_dmd` pipeline to use a `queue.Queue` Producer/Consumer model, running OpenCV, YOLO, and FFmpeg in dedicated threads.
- **🧠 Configurable AI FPS**: The `ai_moments.py` temporal scoring is no longer hardcoded to 2.0 FPS, allowing finer temporal resolution adjustments via the new `analyze_fps` parameter.

## What is New in v7.0.0?
- **🧠 Scoring V2 Engine**: A complete rewrite of the mathematical scoring system. AI Moments now evaluates pure Temporal Signals (Contrast, Entropy, Edge Density, Motion) and Spatial Composition (Readability, Clutter) separately, then applies dynamic strategy weights (`Action`, `Balanced`, `Character`). This massively improves the reliability of extracted moments.
- **🔬 A/B Testing Runner**: Added a dedicated `ab_runner.py` CLI and A/B Testing UI Panel to directly compare Scoring V1 against Scoring V2 on entire video folders. Generates detailed markdown reports.
- **👁️ Cinematic Rule-of-Thirds Framing**: Refined the Auto Action tracker math for close-ups. It now ignores the top 25% of the bounding box (hair/forehead) and targets the next 35% (face region). We also restored the vertical eye safety cap (`cy = min(cy, y + 0.25 * crop_h)`) in the camera builder. This prevents the camera from cropping below the eyes and starting at the nose, keeping both eyes and mouth beautifully framed even on extra-short 4:1 display matrices.
- **🏗️ Tracker Pipeline Architecture**: The monolithic `TrackingEngine.process_frame()` method was completely refactored into a cleanly decoupled Pipeline pattern (Chain of Responsibility) utilizing 12 modular stages (`DetectionStage`, `FaceClippingStage`, `HistorySynthesisStage`, etc.) connected by a strongly typed `FrameTrackingContext`.
- **📝 Dynamic Log Tags**: The engine now emits real-time `[DYNAMIC]` log tags, allowing users to monitor camera cuts and Continuous Scoring Matrix profile transitions directly in the UI Log Panel.

## What is New in v6.3.0?
- **📊 Continuous Scoring Matrix**: Scene detection (Auto Action) no longer relies on a rigid waterfall model. It uses a dynamic, continuous scoring matrix to identify the optimal camera profile (e.g., Platformer, Talking Closeup, Action). The scoreboard is fully visible in the UI logs.
- **🛡️ Auto Detector Fallback (Person → Hybrid)**: When tracking mixed content, if the primary `person` detector fails on a close-up or non-human subject, the engine can now instantly fall back to the `hybrid` detector mid-scene or pre-scan, ensuring a perfect cinematic shot without giving up.
- **🎯 `FIGHTING_2D` Matrix Fix**: Fixed an issue where the Scoring Matrix heavily biased live-action full-body horizontal motion (like panning in a movie) towards the `fighting_2d` preset instead of `action_moving` or `full_body_tall`.
- **🏷️ Semantic Logs for Colorimetry**: Smart Color Boost now tags your scenes directly in the UI logs (e.g., `[Dark + Low Contrast]`, `[Vivid]`) so you know exactly how the AI perceives your footage.
- **🛡️ Thread-Safe Stderr Suppression**: Fixed a critical concurrency bug where multiple parallel conversions would permanently redirect the application's terminal output to `/dev/null`. C-level `stderr` suppression is now fully protected by a `threading.Lock`.
- **📝 UI Log Interception Fix**: Engine `logger.info()` calls (which bypassed the UI and printed directly to the terminal) have been consolidated into the final conversion payload, ensuring that all Auto Action reasoning and scoring matrices appear perfectly inside the application's Log Panel.
- **✂️ Pre-Cropper Body Amputation Fix**: Fixed a critical bug in `analysis.py` where the pre-cropper artificially truncated detection bounding boxes to the top 28% to signal face-priority mode. The smart auto-crop optimizer misinterpreted this artificial face-box as the true bounds of the subject and permanently cropped out the entire body before tracking even began. The pre-cropper now preserves the full body bounding box, leaving dynamic face zooming to the tracker engine.
- **🔗 Config Injection Tracker Fix**: Fixed the root cause of excessive zooming on character hair. `analyzer.py` was never injecting the detected `scene_profile` into the `AutoActionConfig` instance passed to the `TrackingEngine`. Because of this missing link, the tracker couldn't access custom eye offsets and fell back to microscopic defaults (10% body height). The analyzer now explicitly copies `scene_profile` to the config, properly binding the analysis phase to the tracking phase.
- **⚔️ Combat Animation Decapitation Fix**: Fixed a bug where anime combat scenes (`combat_anime.gif`) were misclassified as `TALKING_CLOSEUP`. The classifier mistook the very wide bounding box (covering both fighters) for a single large face. This misclassification forced the `closeup` tracking mode, which brutally skipped the top 25% of the bounding box (assuming it was hair). Added a penalty in `scene_types.py` so very wide aspect ratios (`< 0.85`) can no longer trigger `TALKING_CLOSEUP`, allowing proper fallback to `FIGHTING_2D` or `PLATFORMER` which frame the full body.

## What is New in v6.1.0?
- **🎯 Close-up Hair Detection Fix**: The auto-action tracker now correctly identifies close-up faces (`roi_h > 40 % of frame height`) and skips the top 25 % of the bounding-box (hair) to lock onto the eye region instead of forehead/hair — eliminating the camera drift bug on anime-style content.
- **📸 Face-Priority Camera Fix**: Corrected a `face_priority_mode` miscalculation in `camera.py` where `cy` was placed ~300 px below the face due to using crop height instead of ROI height. The camera now stays locked on the eye region.
- **🔇 C-Level Stderr Suppression**: OpenCV's `[mp3float @ ...] Header missing` messages (which bypass Python's logging system and write directly to file-descriptor 2) are now silenced via a `_quiet_c_stderr()` context manager using `os.dup2`.
- **📐 UI Layout Fixes**: DMD preview no longer crushes the Source/Auto previews (removed `weight=1` from wrong row). Log panel no longer hides Convert and Generate AI Moment buttons.
- **🚌 EventBus Decoupling**: `FILES_ADDED_TO_QUEUE`, `PREVIEW_SOURCE_CHANGED`, and `PREVIEW_REFRESH_REQUESTED` events now fully decouple AI Moments → Left Panel and Middle Panel → Preview Panel.
- **🔤 Code Cleanup**: All source-code comments translated from French to English throughout the codebase.
- **🧪 Test Coverage Expanded**: New dedicated test files — `test_tracker_closeup.py` (8 tests), `test_camera.py` (18 tests, full rewrite), `test_event_bus_integration.py` (13 tests) — covering every bug fixed in this release.

## What is New in v6.0.0?
- **🤖 AI Iconic Moments**: A brand new dedicated tab to automatically analyze entire videos and extract the absolute best "moments" using advanced criteria (Action, Epic cuts, Character presence, Loopability, and DMD Visibility). It even provides a seamless one-click bridge to open the discovered moment in the Converter! [Read the full guide here.](AI_MOMENTS.md)
- **🎬 Studio Timeline & CLI Extraction**: A massive upgrade to the AI Moments engine. Features a brand new interactive Studio Timeline with IN/OUT points and looping playback. Full CLI parity added via the `--ai-moments` flag.
- **🪄 Text Magic (Text Overlay)**: Added full support for text overlays (Fonts, Styles, Background) with built-in animations (`blink`, `scroll_left`, `scroll_up`) directly in the UI.

## What is New in v5.1.0?
- **🧩 Generic Modularity Extended**: The application's core modular design (interfaces for Converter, Tracker, Detector) is now extended to the GIF Search Engine. A generic `ISearchEngine` interface orchestrates DuckDuckGo, Tenor, and Giphy seamlessly without code duplication, ensuring maximum reusability and scalability across the UI and utility scripts.

## What is New in v5.0.0?
- **🏗️ Under-the-hood Refactoring**: Massive architectural overhaul splitting the monolithic scripts into a modular `src/` package (`auto_action`, `converter`, `ui`) for easier debugging and maintainability.
- **🤖 Let me handle it**: Now explicitly enforces visibility scoring for optimal framing.
- **👁️ DMD Quality Scoring & Smart Conversion**: The UI now separates pending files from converted files. Every generated GIF receives a Quality Score (0-100%). Use the **Cleanup Assistant** to instantly trash bad conversions!

## What is New in v4.0.0?
- **🏗️ Modular UI & Engine**: Refactored the UI application to use Multiple Inheritance Mixins for cleaner logic.
- **🎥 Smooth Tracking**: Fixed camera tracking jitter by smoothing look-ahead jumps and preserving X/Y tracking when visibility scoring fails.

## What is New in v3.1.0?
- **🔍 GIF Search Expansion**: Enhanced GIF search quantity limit to 300.
- **🔄 Folder Refresh**: Added folder refresh functionality to rescan and update files in the UI without restarting.

## What is New in v3.0.0?
- **🌐 Built-in GIF Search**: Introduce GIF Search functionality to download GIFs from DuckDuckGo, Tenor, and Giphy directly from the UI.
- **🚥 LED Simulation**: Added LED pixel simulation feature for DMD preview with toggle option to see exactly how it will look on hardware.

## What is New in v2.1.0?
- **📐 Advanced Crop**: Added auto crop features for top and bottom boundaries in the action camera.
- **⚙️ Per-GIF Configuration**: Implement Per-GIF configuration feature for independent settings per file in the batch list.

## What is New in v2.0.0?
- **🪄 Text Magic**: Added support for text overlay directly in GIF conversion.
- **🎨 Smart Color Boost**: Implemented Smart Color Boost for AI-driven colorimetry analysis, drastically improving dark/night scenes.
- **👤 Background Subtraction**: Added support to remove backgrounds.

## What is New in v1.0.0?
- **🚀 Initial Release**: Base converter engine, GUI, HUB75 colorimetry profiles, ping-pong scrolling, and anti-transparency safeguards.
