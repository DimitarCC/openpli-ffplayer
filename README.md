# openpli-ffplayer (serviceext3)

Service type **5002** for OpenPLi enigma2 as a separate package: FFmpeg demuxes,
audio and video go to the hardware decoders of the receiver. Extracted from the
built in "FFPlayer" of OpenViX enigma2 (commit `7348824430`, [PR 1459](https://github.com/OpenViX/enigma2/pull/1459)), whose player is
based on exteplayer3.

**Status:** compile checked, not yet built with OpenEmbedded and not yet run on
a receiver.

## What gets installed

| File | Purpose |
|---|---|
| `Plugins/SystemPlugins/ServiceExt3/serviceext3.so` | registers 5002: playback and recording |
| `Plugins/SystemPlugins/ServiceExt3/plugin.py` | loads the module, settings screen |
| `/usr/lib/enigma2/libenigma2_ext3player.so` | the player, loaded for every playback |
| `/usr/bin/enigma2_ext3host` | the process one playback runs in |
| `/usr/bin/enigma2_exteplayer3` | exteplayer3 command line for other plugins |

If there is no `/usr/bin/exteplayer3`, the service links it to
`enigma2_exteplayer3` when enigma2 starts. An installed exteplayer3 is left alone.

## Build

Copy `contrib/enigma2-plugin-systemplugins-serviceext3.bb` to
`meta-openpli/recipes-openpli/enigma2-plugins/` in openpli-oe-core (branch
`wrynose`), then:

    bitbake enigma2-plugin-systemplugins-serviceext3

FFmpeg: `wrynose` currently has 8.0.3. The player also compiles against 9.1.
It does not compile against 4.4.

## Use

Restart enigma2 after installing. Play a stream by giving its bouquet entry
service type 5002:

    #SERVICE 5002:0:1:0:0:0:0:0:0:0:http%3a//example.com/stream.ts:Name

Settings: plugin browser, **FFPlayer (5002)**.

The plugin provides 5001 and 5002. **ServiceApp** provides them too: while it
is installed, this plugin does not register them; remove ServiceApp and restart
to use these.

## Differences from the OpenViX version

OpenPLi enigma2 lacks some things the built in version uses:

* 4097 cannot be redirected to this player while servicemp3 or
  servicehisilicon is installed (no `redirectPlayback`). Without them the
  plugin provides 4097 itself, and the GStreamer menu entries are not shown.
* No tone mapping of the OSD during HDR playback.
* No video/audio bitrate, HDR type or channel count reported to skins.
* IPTV recordings carry WebVTT/text subtitles as teletext pages, but the changes
  OpenViX made to its teletext parser and DVB player for their timing and track
  switching are part of enigma2 and are not in this plugin.
* The channel list menu has "Switch player: FFPlayer / GStreamer" for IPTV
  services (kept in `/etc/enigma2/iptv_service_player`). Its label is the same
  for every service, a message tells which player was chosen. An address that
  another plugin resolves and starts by itself keeps its own player.
* No 5002 choice added to the service type menus. The movie list menu has
  a "Play with ..." entry for each player installed (FFPlayer, GStreamer or the
  HiSilicon player, and the two of ServiceApp), which can also be assigned to
  its colour buttons.
* Picture in picture is implemented in the service, but depends on the image
  calling `setTarget()` for 5002; not checked on OpenPLi.

On HiSilicon receivers the settings have a "HiSilicon AVPLAY
output": playback through the AVPLAY interface of the SDK instead of the DVB
devices (MPEG-2, H.264, HEVC, MPEG-4 and audio only, picture in picture
included). Audio is decoded to stereo PCM; with audio passthrough set, AC3,
E-AC3, DTS and TrueHD are passed through where the box has the decoders. It adds
slow motion. Live and HLS streams always use the DVB devices.

The FFmpeg of OpenPLi has no E-AC3 encoder enabled, so the "to E-AC3" options
fall back to AC3.

## Sources

* `player/` is `lib/service/ext3/` of OpenViX, unchanged.
* `serviceext3/sharedstream.*` is unchanged apart from one include.
* `serviceext3/serviceext3.{cpp,h}` are ported to the OpenPLi interfaces.

To take over later OpenViX fixes, copy `player/` again (and check
`player/Makefile.am` for new files) and apply the service changes as a diff.

## Licence

GPL v2, see `COPYING` and `player/LICENSE`.
