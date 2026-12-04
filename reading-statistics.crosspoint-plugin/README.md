# Reading Statistics

On readers without Dessen, open File Transfer, connect to the address shown
on the reader from your phone or computer, and select Reading Statistics
on the WebUI Plugins page. Expand the compact panel.

With Dessen enabled, launch Reading Statistics on the reader for the native
dashboard, or use the same WebUI. On supported Razor-Crest firmware the
native application also supports pairing, imported history and server sync.

Local statistics require no account. Overview shows tracked reading time,
activity, calendar and time of day. Books shows recorded reading history.
The WebUI does not modify the device reading log.

Server: select CrossPoint Sync or Techy-Notes Sync, then enter your sync
username and password. Combined statistics are fetched from that service.
By default credentials are held in the open browser page only. Optional Remember login on this reader saves a reusable MD5 authentication key in web-sync-login.json on the SD card, not the original password. Anyone with access to this file could access your sync account. Only enable this on a trusted device. Disconnect removes the saved login. Native sync and browser
server settings are independent. Browser history upload is not yet enabled;
use native sync. Server totals and available book counters depend on the
service and the history already uploaded.

Sleep: select Device or All devices (after connecting a server), choose
metrics, daily goal, top/bottom position, and a border (Plain, Ripped paper,
Receipt) with a separate decorator (None, Tiny books, Flowers, Cats, Dogs,
Birds, Airplanes).
Tap the preview to enlarge. Save preferences, then select Refresh Sleep
Overlay whenever you want the displayed statistics updated. The reader display is automatically selected when recognized, with manual
radio selection and Other (480 x 800) as a fallback. A compatible
transparent sleep mode is required, e.g. Cover + Transparent. The PNG
overlay is separate from the wallpaper. Existing overlays from other
sources are not overwritten; remove our overlay using the provided button.
The universal build preserves the tested r23 native application (102 KiB). Configure transparent overlays in the WebUI. Existing native full-screen settings remain separate.

Install every file listed in manifest.json under
/.crosspoint/plugins/reading-statistics/ (or the supported /plugins root).
Do not delete your reading history or native pairing credentials when
updating.

WebUI can also save a server metrics snapshot for the full native variant. The 102 KiB guest in this package does not have the native overlay editor.

WebUI overlays support Top, Middle and Bottom with 40 px top and 64 px bottom clearance. The 102 KiB guest retains the old native navigation and does not include the native overlay or calendar cache changes.

The WebUI now preserves validated historical checkpoint titles and progress. The 102 KiB guest retains the older native history parser; native/WebUI historical parity and native overlay editing require the full variant.

Distribution: both variants share plugin ID and version 0.1.17. Existing installers use the 102 KiB universal package. Variant-aware installers can choose the 132 KiB full package when at least 2 MiB of PSRAM is reported. Native functionality still depends on firmware support; Dessen is under development. Preserve existing settings and history when changing builds.
