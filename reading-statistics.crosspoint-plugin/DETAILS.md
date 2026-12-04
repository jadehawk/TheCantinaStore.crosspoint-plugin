# Reading Statistics

A universal plugin with a compact responsive WebUI dashboard and an optional
on-device Dessen application. Works with CrossPoint's existing browser plugin
API; no account is needed for local history. Expand the plugin card to browse
Overview, Books, Sleep and Server. Server statistics can be read from
CrossPoint Sync or Techy-Notes Sync using explicitly entered sync credentials.
Optional remembered login saves a reusable authentication key on the SD card; it is not encrypted and must be treated as a password. Browser uploads remain disabled pending safe duplicate-session reconciliation.

Sleep overlays are generated on demand in the browser and saved as a
transparent PNG. Choose local or combined statistics, a daily goal, position
and independent paper borders and small monochrome decorators, including airplanes. Refresh manually to update the overlay.
A compatible transparent sleep mode is required. The plugin does not replace
the underlying wallpaper or another plugin's overlay.

Dessen: clean hosts provide local native statistics. Updated Razor-Crest
hosts provide enhanced native history, pairing, upload and sync. The native
application remains the tested r23 102 KiB guest. This universal package includes the r30 WebUI improvements; native overlay editing is not included.

WebUI can also save a server metrics snapshot for the full native variant. The 102 KiB guest in this package does not have the native overlay editor.

WebUI overlays support Top, Middle and Bottom with 40 px top and 64 px bottom clearance. The 102 KiB guest retains the old native navigation and does not include the native overlay or calendar cache changes.

The WebUI now preserves validated historical checkpoint titles and progress. The 102 KiB guest retains the older native history parser; native/WebUI historical parity and native overlay editing require the full variant.

Distribution: both variants share plugin ID and version 0.1.17. Existing installers use the 102 KiB universal package. Variant-aware installers can choose the 132 KiB full package when at least 2 MiB of PSRAM is reported. Native functionality still depends on firmware support; Dessen is under development. Preserve existing settings and history when changing builds.
