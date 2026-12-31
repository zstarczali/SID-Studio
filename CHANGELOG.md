# Changelog

## 1.9.4 - 2026-12-31

- Classic Mac theme: the × close button sits in the middle of its frame in the Classic Mac title bars; before, there was more room above it than below, and its height depended on the font.

## 1.9.3 - 2026-12-30

- Four new themes, the same as in C64 Visual Assembler: **Norton Commander** (the DOS file manager in text mode: blue panels in double cyan frames, yellow highlights, a cyan menu bar), **Classic Mac** (Mac OS 7 to 9: striped title bars, thin black frames), **Windows 11 Light** and **Windows 11 Dark** (rounded windows, one blue accent). Pick them with **Toggle theme** on the toolbar.
- The window title, the splash screen and the About window say **Visual SID Studio**.
- About: the new VMA logo, the same as in C64 Visual Assembler.

## 1.9.2 - 2026-12-24

- Donation: the toolbar button is now called **Buy me a coffee**, in every language, and its icon is a pink coffee cup instead of the heart. It opens the same donation page.

## 1.9.1 - 2026-12-10

- SID Editor: the toolbar button of an open window (**Horizontal tracker**, **Channel spectrum**, **Channel curves**, **Virtual keyboard**, **Detach tracker**) is highlighted in the theme's colour.
- SID Editor: the **Virtual keyboard** button also closes the keyboard; it could only open it.

## 1.9.0 - 2026-12-10

- SID Editor: the **Song** row is one line, however long the song is: an LCD shows the steps around the selected one, and a dial steps through them (drag, mouse wheel or keys). During playback it follows the playing step.
- SID Editor: the position display stands at the right end of the **Play** / **Stop** row. The **SID 1** and **SID 2** volume knobs and **PAL / NTSC** are in the row above it; with one SID, the second chip's volume and address show too, disabled.
- SID Editor: the **Record**, **Play**, **Stop**, **Pause** and **Metronome** buttons are square, in VA-VK and the horizontal tracker too.
- SID Editor: the orange controls are in the **Black** theme only; **Dark** and **OLED** use their own blue. In the **Light**, **Starlight** and **Beige** themes the tracker is light.
- SID Editor: the LCDs (the song, the position, the instrument on VA-VK) are dot-matrix displays, the same in every theme: yellow-green with dark characters, or black with red ones.
- SID Editor: the highlight of the pill-shaped buttons slides to the chosen one.
- **Import .sid** follows the original more closely: slides (portamento) become `U` / `D` effects, slow arpeggios wave tables, a tune whose note table is off-pitch is retuned, and the rows follow the tune's tempo better.

## 1.8.9 - 2026-12-10

- SID Editor: a new look. The controls stand in rounded panels (instrument; sound; filter and gate; wave / arpeggio table), the knobs are larger, with their name above and their value below, and the switches are round. In the **Dark**, **OLED** and **Black** themes the editor is charcoal with orange; the other themes keep their own colours.
- SID Editor: the waveform, **RING** / **SYNC**, **LP / BP / HP**, **Play**, **SID** and **PAL / NTSC** are pill-shaped buttons, and the ADSR graph is drawn in the theme's colour.
- SID Editor: **Previous instrument** and **Next instrument** buttons (**‹** and **›**) beside the instrument list.
- SID Editor: the window is wider (1180 px), **Master volume** is in the header, and the ADSR knobs are labelled **Attack**, **Decay**, **Sustain** and **Release**.

## 1.8.8 - 2026-12-08

- Christmas theme: a pressed toolbar button (SID Editor, SID Player, the Christmas tree, the update button) is lit in its own garland colour instead of turning into a white block.

## 1.8.7 - 2026-11-28

- SID Player: a tune with several subtunes starts from its **first subtune** when you pick it again (in the playlist, with **Next** / **Previous**, or as an HVSC or Modland result), also when its subtunes had played on, or when the file names a later start song. Before, it went on with the subtune where it had stopped.
- SID Player: **First subtune** and **Last subtune** buttons (**|‹** and **›|**) next to **‹ 1 / 3 ›**.
- SID Player: the subtune buttons work while a tune is still starting. Before, a click in the first moments only changed the number, and the old subtune played on.
- SID Editor and SID Player: no click at the start of a tune with VA SID Core (note previews, Play and .sid files): the chip settles on its volume before the first sample, as it did on reSID. With reSID on the 6581 the SID Player starts without its thump too. Switching to another tune fades the old one out in 40 ms instead of cutting it off mid-wave, which clicked on the 6581.
- Splash screen: the **Studio** lettering is text now, in the same font and size as on the C64 Visual Assembler splash (it was part of the picture and a third larger).

## 1.8.6 - 2026-11-27

- MIDI controllers on the knobs: right-click a knob (instrument parameters, master volume, the VA-VK instrument knob, the player volume) and choose **MIDI Learn (hardware knob)**, then turn a knob or fader on your MIDI controller: from then on it drives that knob, over its whole range. A mapped knob shows its CC number; the same menu removes one mapping or all of them. The mappings are kept between sessions.
- MIDI controllers on the buttons: right-click Play, Pause, Stop, Record, Undo or Redo (on the toolbar, in the piano roll or in VA-VK) → **MIDI Learn (hardware button)**, then press a button or pad on your MIDI controller: a transport button (Control Change) or a pad (a note, which then no longer plays) presses that button, once per press, while it is enabled. The mapping is saved with the knob mappings.
- Connect MIDI is remembered: after you connect once, the app connects again at start, without a message, and selects the same MIDI input (found by its id, or by its name when the system gave it a new id). If that input is not there, nothing is selected and no other input stands in; it is picked up when you plug it in. Choose **No MIDI input** in the list to stop it.
- MIDI files: **Files → Export MIDI (.mid)…** saves the song as a Standard MIDI File (format 1, a track per voice, MIDI note = SID note + 12, tempo from the speed and PAL / NTSC, note-offs and gate timer as the player plays them, instrument changes as program changes). **Files → Import MIDI (.mid)…** reads format 0 / 1 files: pick up to 3 (or 6) tracks or channels (drum channel 10 off by default), the rows per beat and the instruments (one per track or the current one); notes are quantized to rows, the highest note of a chord is kept (or chords spread to free voices), tempo changes become `F` effects. The import can be undone.
- The MIDI settings (knob and button mappings, the remembered input, the connect at start) are also kept in the app's config file, so they survive a new WebView profile.
- The splash screen and the About window show the **Studio** lettering of C64 Visual Assembler.

## 1.8.5 - 2026-11-23

- Wave / arpeggio table: a step can have its own **length**, **pulse width** and **filter** (cutoff, resonance, mode, routed voices), under the **…** button of the step, and a table can have 64 steps. The exported 6502 player plays them; tunes without such steps get no extra tables. The UltimateBasic export leaves the pulse width and the filter out. Files with such steps need 1.8.5 or later.
- .sid import: speech and other sounds that step the waveform, pulse width and filter from frame to frame (GoatTracker tables) come in as such steps instead of one sweep per note. GoatTracker's hard restart (ADSR `0F 00`) is recognized.

## 1.8.4 - 2026-11-19

- Shared SID emulation: VA SID Core, reSID and the cycle-exact 6510 / CIA / VIC-II now come from one library, [va-sid](https://github.com/zstarczali/VA-SID), which C64 Visual Assembler uses too, so both apps play every tune the same way. The sound does not change.
- About shows the VA-SID version next to the VMA version.

## 1.8.3 - 2026-11-17

- SID Player: **Fade out at the end** (Settings: Off / 5 / 10 / 15 s, 10 s by default). Many SID tunes and modules never end, they just loop; the player now fades a tune out over its last seconds (its HVSC or module length, otherwise 3 minutes), then moves on, and stops after the last tune of the playlist or the results. With the fade off, the last SID tune keeps playing as before.
- HVSC and Modland results: the next result is downloaded during the last 30 seconds of a tune, so the switch has no gap. Before, the ended tune looped back to its start for a moment while the next one downloaded.
- HVSC and Modland results: the result list keeps its scroll position while it updates; it no longer jumps to the top after a click.
- License: the original VA SID Studio code is now MIT-licensed; VICE- and reSID-derived parts keep their GPL terms (see THIRD_PARTY_NOTICES.md).

## 1.8.2 - 2026-11-16

- HVSC and Modland results: clicking a tune plays it without adding it to the playlist, and when it ends the next result plays, in order (Next and Previous step through the results too). **+** still adds a tune to the playlist; playing a playlist entry goes back to the playlist.

## 1.8.1 - 2026-11-13

- Five new themes: **Ruby** (deep red), **Amethyst** (cool purple), **Phosphor** (a green phosphor monitor), **Retro 80s** (synthwave: a violet night, neon pink and cyan, a sunset stripe on top and a neon grid rising from the bottom) and **Retro 8-bit** (an 8-bit home computer on a CRT: blue-violet panels, yellow keys, one monospace font, square corners, hard pixel shadows and scanlines). Pick them with **Toggle theme** on the toolbar.
- Channel curves: the window opened from the SID Editor can be resized again with its corner grip (the grip had slipped out of the window).
- Tauri 2.12: the app runs on Tauri 2.12 (wry 0.57, WebView2 bindings 0.39).

## 1.8.0 - 2026-11-12

- SID Editor legato: the new **L** effect starts a note under the held gate, without retriggering the envelope and without a gate timer or hard restart before it. Type it as `D-4 L`; after a released gate it plays as a plain note. The exported 6502 player plays it the same way; the UltimateBasic export writes it as a plain note.
- Wave / arpeggio table: a step can have **gate off**, which releases the gate from that step until the next note (drums, plucks inside one note). Saved in the `.bin` with the table.
- .sid import: legato notes come in as **L** notes instead of retriggered ones (a legato note gives way where a row needs an `F` effect), a gate released inside a note becomes a gate-off table step so the tune's own ADSR stays, the silent intro is made of whole rows, and gate timers and hard restarts are read more exactly. Imported tunes sound closer to the originals.
- VA SID Core 1.3: the 8580's voices have their small DC level, so `$D418` digis play quietly on the 8580, as on the real chip. The new **8580 digi boost** setting puts a DC level on EXT IN, as VICE does, and makes them loud, in both engines; it switches at once while a tune plays.

## 1.7.2 - 2026-11-12

- Spectrum analyzer: the **Channels** view follows the **Bands** setting for MOD and other tracker modules too. Each module channel shows a spectrum estimated from its note and VU level (the harmonics of the note), and its panel is labelled with the note, instead of a single VU bar.

## 1.7.1 - 2026-11-11

- Start: the main window appears only once the page has loaded, at its saved size and place, so no empty default-size window flashes up first.
- SID Player toolbar: separators between the groups of buttons (analyzer and volume, collections, playlist files, playlist clean-up).
- Manual: new screenshots (Modland, Channel curves, the Channels view of the Spectrum analyzer) and the Update server setting.

## 1.7.0 - 2026-11-09

- Playlist ratings: a tune can get 1 to 5 stars instead of a single favourite mark. Stars are saved in the playlist file; a playlist saved earlier keeps its favourites as one star.
- Remove duplicates: a new SID Player button removes tunes that are in the playlist more than once (the same HVSC or Modland path, or identical bytes). Keep only starred tunes removes the rest of the list after a question.
- Opening playlists: a `.sidpl` file opens in the SID Player with a double click or Open with, also while the app is already running.
- A spinner shows on a tune while it downloads from HVSC or Modland, and a second click on a tune that is still downloading no longer adds it twice.
- MOD Player buffer: a new setting for how many seconds of a module are rendered ahead, like the SID Player buffer. Playback still starts and seeks quickly.
- Normalize volume: when a quiet intro was raised and a louder part follows, the gain drops at once before that part plays, so it no longer clips.
- A sample playlist of tracker modules, `samples/MOD Samples.sidpl`, in the repository.

## 1.6.0 - 2026-11-07

- Channel curves: a shared toolbar window in the SID Player and SID Editor shows a scrolling level curve and a large note name for every channel. Works with SID tunes, tracker playback and MOD/tracker modules; a two-SID tune shows all six voices. SID levels are estimated from the played registers and envelope; module levels come from libopenmpt channel VU values, with note names from pattern rows.
- The Channel curves toolbar button toggles the window and follows its actual visibility. The open/closed state, window position and size are remembered across restarts.
- Spectrum analyzer: a Mix / Channels selector switches between the mixed audio spectrum and separate channel panels. SID channel spectra are estimated from registers; module channel panels show VU levels, not individual frequency spectra. Multiple SID chips are displayed separately.
- Window controls: Channel curves follows the app theme and uses the shared draggable header. Small explicit resize grips work independently of macOS WebKit's native resize handle; analyzer window sizes are saved after pointer and keyboard resizing.

## 1.5.1 - 2026-11-07

- SID Player: automatically plays the remaining subtunes of a SID file in sequence before moving to the next playlist entry, including with shuffle enabled. A new toolbar toggle enables or disables this behavior and remembers the setting across restarts. Uses HVSC subtune lengths when available, otherwise three minutes per subtune.
- Donation: the toolbar button appears only after ten minutes in each app session.

## 1.5.0 - 2026-11-06

- Donation: a new toolbar button (the pink heart) opens the donation page on c64va.pro in the browser, where you can support the development with any amount through PayPal, as in Visual Assembler.

## 1.4.0 - 2026-11-05

- Amiga and tracker modules in the SID Player: the new **Modland** panel searches the Modland collection (about 177,000 playable modules: Protracker, Soundtracker, OctaMED, Oktalyzer, Future Composer, Digibooster, Fasttracker 2, Screamtracker, Impulse Tracker and others) by title, composer or format, like the HVSC panel. Modules are downloaded one by one and cached. Dropped `.mod`, `.xm`, `.s3m`, `.it`, `.med` … files play too. The modules play with libopenmpt 0.8.10 (WebAssembly, in a worker); seeking, pausing, subsongs, the volume and the spectrum work as with SID tunes.
- Top 50: a star button in the HVSC and the Modland panel lists the 50 most popular C64 tunes and 50 Amiga tunes, the way Random lists random ones. The lists come from Remix64: its statistics of the most remixed SID files and its C64 and Amiga remix charts (the originals most often remixed there).
- Normalize volume: a new SID Player button plays every tune, SID or module, at about the same loudness (raised or lowered towards one level, by at most 12 dB, without clipping). A module is measured whole when it opens; a SID tune on its first two seconds, then the level follows it slowly.
- Horizontal tracker: the Paste button pastes at a yellow marker (the last click, or a click on the ruler), which moves past each paste; Ctrl+V pastes at the row under the mouse. Ctrl+V and the other keys also work after a click on a header button.
- Check for update: a new toolbar button, and a check at every start. A new version downloads and installs from the app, which then restarts; Skip this version stops the question at start (the button stays lit). The server can be changed in Settings.
- Christmas theme, offered in December only: night blue, pine green and white, with every button and accent in an ornament's colour. Afterwards the app goes back to the theme you had before.
- Exit: a new toolbar button saves the tune and the playlist, then closes the app.
- Playlist name: the name of the `.sidpl` file you opened or saved shows above the list, and saving offers it as the file name.
- The window's title follows what plays: MOD Player for a module, SID Player for a SID tune; when nothing plays, MOD Player with the Modland panel open.
- About: the module player's license (libopenmpt, BSD-3-Clause).

## 1.3.3 - 2026-11-03

- Horizontal tracker: select notes with a frame (Shift+drag) or Ctrl+click, then cut, copy, paste or delete them with the new header buttons or Ctrl+X / C / V and Del. A paste goes to the row under the mouse, or to the tracker cursor.
- Quantize: Q or the new button moves the selected notes to the nearest row of the grid (2, 4, 8 or 16 rows, in the tracker toolbar), keeping their lengths. With On record checked, a recording is quantized when it stops.
- Undo and Redo in the horizontal tracker's header too.
- Deleting a note keeps the end of the note before it, and a paste over a longer note leaves no stray note-off.
- Delete instruments: − next to + deletes the current instrument (its notes play the one before it, after a question), and Files → Delete unused instruments removes the ones no note plays. The tracker's numbers follow.
- Song volume: Vol, a knob in the tracker toolbar, is the tune's volume; a two-SID tune has one for each chip (SID 1, SID 2). Instruments no longer have a volume of their own, so they cannot override each other's any more; a tune saved earlier takes its first instrument's volume.
- PAL / NTSC: a switch next to BPM. NTSC runs 60 frames a second on the NTSC clock: the preview, the BPM, the exported player's note table and the .sid header follow it.

## 1.3.2 - 2026-11-02

- Linux: the SID Player and the SID Editor stayed silent where the GStreamer plugins were missing. The AppImage now carries them, and the `.deb` and `.rpm` packages depend on them.
- Undo and Redo in the SID Editor: two new buttons in the tracker toolbar, or Ctrl+Z and Ctrl+Y, up to 100 steps. A whole recording is one step.
- Tempo: the tracker's tempo field is now called Frames/row: a higher number is slower. BPM next to it shows the resulting tempo.
- Moving notes in the horizontal tracker: drag a note's body to move it in time and pitch. It keeps its length, instrument and effect, and stops a row short of the voice's next note.
- Note length in the horizontal tracker: a note's right end is easy to catch now, even on a one-row note (double arrow cursor, bright bar). It stops at the voice's next note, instead of deleting it.
- Connect MIDI: on Windows the web view no longer asks for permission in a dialog of its own.
- Loading a .bin: the tracker opens on the selected first song step; a tune whose song does not start with pattern 0 showed pattern 0 instead.
- SID Player Pause: it pauses every time now (a chunk rendered at that moment, or a note from the SID Editor, could switch the sound back on), and pressing it again continues.
- Stop in Play: All: the tracker returns to the pattern that was open before playback, instead of staying on the last one played.
- Poly record from MIDI: with **Poly record** on, the keys held while recording go to voices of their own, and a release writes a note-off.
- No click on reSID: neither before notes played live, nor on the first note of a tune that does not begin on the first row, with either the 6581 or the 8580.

## 1.3.1 - 2026-11-02

- macOS 26: the app icon fills the whole icon shape, with no light frame around it. It is an Icon Composer package (`src-tauri/icons/AppIcon.icon`), compiled to `Assets.car` at build time; building for macOS needs Xcode 26. Older macOS versions keep `icon.icns`.
- readme: what to do about a blank window on Linux with `Failed to create GBM buffer`.

## 1.3.0 - 2026-11-01

### SID engine

- reSID in place of WebSID: the SID Player and the SID Editor play on the native backend, on resid-rs (a Rust port of
  reSID, the default) or on VA SID Core, both with the MOS 6581 or 8580. A saved WebSID setting moves to reSID.
- Seeking, stereo 2SID and 3SID tunes and the C64 core work with both engines.
- **Play: All** plays the frame-exact JS model of the exported player, like every other preview. The exported player
  and the `.sid` export do not change.
- `src-tauri/vendor/resid-rs` is resid-rs 1.1.1 with one fix: the resampler's FIR interpolation overflowed 32 bits
  (`VENDORED.md`).
- SID Player buffer in seconds: the tune is rendered 10, 15, 20 or 30 s ahead.
- About: reSID and resid-rs in place of the WebSID credit.

### SID Player

- HVSC: the search panel can search composer names only (All / Composer).

### SID Editor

- Tracker keys: the upper row played a semitone too high from `R` on, and F could not be entered from it.

### .sid import

- Closer to the original, measured on the 13 sample tunes against their replay: filter sweeps (also after the waveform went silent, filter tables, LFOs), the pulse range and speed, wave tables (the frames before the next note no longer break a period, steps can last several frames: 1,600 cut tables became 30), and the release of short drum hits (hard restart only when the tune zeroes the ADSR with the gate).

### Window

- The web view's own right-click menu (Refresh, Save as, More tools) is gone; text fields keep theirs for copy and paste.
- VA-VK: the active window's header was unreadable on the light themes.
- SID Editor: the editor itself comes to the front when active, over its floating panels. The VA-VK button brings it back from behind.

### Manual

- New user manual in English: `VA SID Studio Manual.md`, printed to `docs/VA SID Studio Manual.pdf`. The installers carry the PDF, and the new Manual toolbar button opens it.

## 1.2.0 - 2026-11-01

### Two SIDs

- SID Player: VA SID Core plays PSID v3 / v4 tunes with two or three SIDs, in stereo: SID 1 left, SID 2 right, a
  third SID in the centre. Mono tunes stay mono.
- SID Editor: a tune has one or two SIDs (`SID: 1 / 2` in the tracker row), so 3 or 6 voices. Tracker, selection,
  paste, keyboard navigation and the horizontal tracker all follow; dropping the second SID asks first if its voices
  are in use.
- SID Editor: the second SID's address can be set to anything a PSID header can state: `$D420`-`$D7E0` and
  `$DE00`-`$DFE0`.
- Filter and volume are per SID: a voice drives the filter of its own chip.
- Preview in stereo on VA SID Core and the Web Audio synth; WebSID gets the second SID from the PSID header.
- Export: the `.asm` and `.sid` exports have a 6-voice player and a PSID v3 header with the second SID's address.
- `.sid` import: a two-SID tune becomes six voices and keeps its second SID address. With three SIDs the first two
  are imported, with a notice.
- Save: two-SID tunes use a new `.bin` format (`0xFC`). One-SID tunes keep the old format, and old saves still load.

Limits: the `.asm` and `.sid` exports of a two-SID tune hold at most 46 patterns. The UltimateBasic export holds the
first three voices only. The BASIC DATA export numbers its lines further apart for two-SID tunes.

### SID Editor

- New channel spectrum window: one 16-band analyzer per voice during tracker playback. It is computed from the played
  registers (frequency, waveform, pulse width, approximated ADSR, filter, volume), not from the audio, so ring
  modulation, sync and filter resonance do not show, and neither do notes played from the keyboard or MIDI.
- Horizontal tracker: the instrument list fills the full width in even columns and scrolls after about four rows. With
  many instruments it used to squeeze the note view to almost nothing. The help text has its own line.
- Removed the separate `New tune` button; `Files > New tune` remains.

### Other

- Settings: the LCD colour, SID engine and SID chip are loaded at startup. They used to wait for the SID Editor's
  first opening, so the LCD looked green and the SID Player used WebSID until then.
- About: removed the VICE credit line. The README still states the VICE origin and license of the C64 emulation.
- GitHub Actions: a `Build installers` workflow for Windows and macOS (x64, ARM64) and Linux (x64), started by hand or
  by a `v*` tag.
- Tests: two session tests that shared global state no longer run at the same time.
