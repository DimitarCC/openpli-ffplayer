from os.path import exists

from enigma import eServiceReference, eTimer

from Components.ActionMap import ActionMap
from Components.config import config, ConfigSelection, ConfigSelectionNumber, ConfigYesNo, getConfigListEntry
from Components.ConfigList import ConfigListScreen
from Components.Label import Label
from Components.Sources.StaticText import StaticText
from Components.SystemInfo import BoxInfo
from Navigation import Navigation
from Plugins.Plugin import PluginDescriptor
from Screens.MessageBox import MessageBox
from Screens.PictureInPicture import PictureInPicture
from Screens.Screen import Screen
from Tools.Directories import resolveFilename, SCOPE_PLUGINS

# The service reads these by name, so they exist before the first playback.
config.misc.ext3_aac_swdec = ConfigSelection(default="0", choices=[("0", _("Off")), ("1", "AAC"), ("2", "AAC LATM"), ("3", "AAC + AAC LATM")])
config.misc.ext3_ac3_swdec = ConfigYesNo(default=False)
config.misc.ext3_eac3_swdec = ConfigYesNo(default=False)
config.misc.ext3_dts_swdec = ConfigYesNo(default=False)
config.misc.ext3_mp3_swdec = ConfigYesNo(default=False)
config.misc.ext3_wma_swdec = ConfigYesNo(default=False)
config.misc.ext3_downmix = ConfigYesNo(default=False)
config.misc.ext3_lpcm_injection = ConfigYesNo(default=False)
config.misc.ext3_hisi_avplay = ConfigYesNo(default=False)
config.misc.ext3_no_pcm_resampling = ConfigYesNo(default=False)
config.misc.ext3_dts_ac3 = ConfigYesNo(default=False)
config.misc.ext3_truehd_ac3 = ConfigYesNo(default=False)
config.misc.ext3_dts_eac3 = ConfigYesNo(default=False)
config.misc.ext3_truehd_eac3 = ConfigYesNo(default=False)
# HE-AAC to AAC-LC: must be on, otherwise HE-AAC audio is always silent. Not in the settings screen.
config.misc.ext3_heaac_aaclc = ConfigYesNo(default=True)
config.misc.ext3_passthrough_fix = ConfigYesNo(default=False)
config.misc.ext3_passthrough_fix_delay = ConfigSelectionNumber(min=0, max=5000, stepwidth=100, default=0)
# seconds behind the live edge a live DASH stream starts, 0: chosen by FFmpeg, at least 12
config.misc.ext3_dash_live_delay = ConfigSelection(default="0", choices=[("0", _("Automatic"))] + [(str(x), _("%d seconds") % x) for x in (4, 5, 6, 7, 8, 9, 10, 12, 15, 20, 30)])
config.misc.ext3_debug = ConfigYesNo(default=False)
config.recording.iptv_single_connection = ConfigYesNo(default=False)

SETTINGS = (
	(_("AAC software decoding"), config.misc.ext3_aac_swdec),
	(_("AC3 software decoding"), config.misc.ext3_ac3_swdec),
	(_("E-AC3 software decoding"), config.misc.ext3_eac3_swdec),
	(_("DTS software decoding"), config.misc.ext3_dts_swdec),
	(_("MP3 software decoding"), config.misc.ext3_mp3_swdec),
	(_("WMA software decoding"), config.misc.ext3_wma_swdec),
	(_("Stereo downmix"), config.misc.ext3_downmix),
	(_("LPCM injection"), config.misc.ext3_lpcm_injection),
	(_("Disable PCM resampling"), config.misc.ext3_no_pcm_resampling),
	(_("Transcode DTS to AC3"), config.misc.ext3_dts_ac3),
	(_("Transcode DTS to E-AC3"), config.misc.ext3_dts_eac3),
	(_("Transcode TrueHD to AC3"), config.misc.ext3_truehd_ac3),
	(_("Transcode TrueHD to E-AC3"), config.misc.ext3_truehd_eac3),
	(_("AC3 passthrough fix"), config.misc.ext3_passthrough_fix),
	(_("AC3 passthrough fix delay (ms)"), config.misc.ext3_passthrough_fix_delay),
	(_("DASH distance to live"), config.misc.ext3_dash_live_delay),
	(_("One connection for playback and recording"), config.recording.iptv_single_connection),
	(_("Write player log to /tmp/ffplayer.log"), config.misc.ext3_debug),
)

# MPEG-2, H.264, HEVC, MPEG-4 and audio only, audio as PCM or passed through; live and HLS streams use the DVB devices
if BoxInfo.getItem("HasHiSi"):
	SETTINGS += ((_("HiSilicon AVPLAY output"), config.misc.ext3_hisi_avplay),)

# Importing the module registers service type 5002.
try:
	from Plugins.SystemPlugins.ServiceExt3 import serviceext3
except ImportError as err:
	print("[ServiceExt3] cannot load the service:", err)
	serviceext3 = None


class ServiceExt3Setup(ConfigListScreen, Screen):
	skin = """
		<screen name="ServiceExt3Setup" position="center,center" size="800,520" title="FFPlayer (5002) settings">
			<widget name="config" position="10,10" size="780,400" scrollbarMode="showOnDemand" />
			<widget name="status" position="10,420" size="780,50" font="Regular;20" />
			<widget source="key_red" render="Label" position="10,475" size="180,35" font="Regular;20" halign="center" valign="center" backgroundColor="#9f1313" />
			<widget source="key_green" render="Label" position="200,475" size="180,35" font="Regular;20" halign="center" valign="center" backgroundColor="#1f771f" />
		</screen>"""

	def __init__(self, session):
		Screen.__init__(self, session)
		self.setTitle(_("FFPlayer (5002) settings"))
		ConfigListScreen.__init__(self, [getConfigListEntry(text, item) for text, item in SETTINGS], session=session)
		self["key_red"] = StaticText(_("Cancel"))
		self["key_green"] = StaticText(_("Save"))
		if serviceext3 is None:
			status = _("The service could not be loaded, see the enigma2 log.")
		elif not serviceext3.available():
			status = _("Not active: ServiceApp is installed (it provides 5002) or the player files are missing.")
		else:
			status = _("Changes apply from the next playback.")
		self["status"] = Label(status)
		self["actions"] = ActionMap(["SetupActions", "ColorActions"], {
			"cancel": self.keyCancel,
			"red": self.keyCancel,
			"save": self.keySave,
			"green": self.keySave,
			"ok": self.keySave,
		}, -2)


def openSetup(session, **kwargs):
	session.open(ServiceExt3Setup)


def playMovieWith(serviceType, session, service):
	"""Plays the file selected in the movie list with the given player."""
	from Screens.InfoBar import InfoBar
	from Screens.MovieSelection import MovieSelection
	# the movie list is on top again when its menu or one of its buttons calls this
	movieList = session.current_dialog
	if not isinstance(movieList, MovieSelection) or service is None or service.flags & eServiceReference.mustDescent:
		return

	def play(answer):
		if answer:
			ref = eServiceReference(serviceType, 0, service.getPath())
			ref.setName(service.getName())
			if movieList.list.playInBackground:  # the preview
				movieList.list.playInBackground = None
				session.nav.stopService()
			movieList.saveconfig()
			movieList.close(ref)  # whoever opened the list plays it

	InfoBar.instance.checkTimeshiftRunning(play)


def playWith4097(session, service, **kwargs):
	playMovieWith(4097, session, service)


def playWith5001(session, service, **kwargs):
	playMovieWith(5001, session, service)


def playWith5002(session, service, **kwargs):
	playMovieWith(5002, session, service)


def pluginInstalled(name):
	return any(exists(resolveFilename(SCOPE_PLUGINS, "SystemPlugins/%s/plugin.%s" % (name, ext))) for ext in ("py", "pyc", "pyo"))


def moviePlayers():
	"""The players of this box for the movie list menu: (label, function that plays with it)."""
	ffplayer = serviceext3 is not None and serviceext3.available()
	ffplayer4097 = serviceext3 is not None and serviceext3.takesOver4097()
	players = []
	if ffplayer:
		players.append((_("Play with FFPlayer"), playWith5002))
	elif ffplayer4097:
		players.append((_("Play with FFPlayer"), playWith4097))
	if not ffplayer4097:  # else 4097 is FFPlayer, listed already
		if pluginInstalled("ServiceHisilicon"):  # it takes 4097 over from servicemp3
			players.append((_("Play with HiSilicon player"), playWith4097))
		elif pluginInstalled("ServiceMP3"):
			players.append((_("Play with GStreamer"), playWith4097))
	if pluginInstalled("ServiceApp"):
		players.append((_("Play with GstPlayer (ServiceApp)"), playWith5001))
		players.append((_("Play with ExtePlayer3 (ServiceApp)"), playWith5002))
	return players


class ServicePlayer:
	"""The player chosen in the channel list for an IPTV service, which overrides the type of its reference."""

	FILENAME = "/etc/enigma2/iptv_service_player"
	PLAYERS = {4097: "GStreamer", 5002: "FFPlayer"}

	def __init__(self):
		self.data = {}  # eServiceReference.toCompareString() -> 4097 or 5002
		try:
			with open(self.FILENAME) as f:
				for line in f:
					key, separator, player = line.strip().rpartition("|")
					if separator and player in ("4097", "5002"):
						self.data[key] = int(player)
		except OSError:
			pass  # nothing chosen yet

	def isIPTV(self, ref):
		"""Stream services only: not DVB (type 1, also with a url) and not local files."""
		if not ref or ref.type not in self.PLAYERS:
			return False
		path = ref.getPath()
		return "://" in path and not path.startswith("file:")

	def chosen(self, ref):
		return self.data.get(ref.toCompareString()) if ref else None

	def apply(self, ref):
		player = self.chosen(ref)
		if not player or player == ref.type:
			return ref
		return eServiceReference("%d:%s" % (player, ref.toString().split(":", 1)[1]))

	def toggle(self, ref):
		"""Returns the player the service is played with from now on."""
		player = 4097 if (self.chosen(ref) or ref.type) == 5002 else 5002
		if player == ref.type:
			self.data.pop(ref.toCompareString(), None)
		else:
			self.data[ref.toCompareString()] = player
		try:
			with open(self.FILENAME, "w") as f:
				f.writelines("%s|%d\n" % item for item in sorted(self.data.items()))
		except OSError as err:
			print("[ServiceExt3] cannot save the chosen player:", err)
		return player


servicePlayer = ServicePlayer()
messageTimer = eTimer()


def playChosenPlayer(nav, playref, event, infobar):
	"""Navigation.playServiceExtensions: plays the service with the player chosen for it."""
	if servicePlayer.apply(playref) is playref:
		return playref
	# enigma2 stops at the first extension that changes the reference: the others, which may
	# turn its address into another one, run first
	original = playref.toString()
	for extension in Navigation.playServiceExtensions:
		if extension is playChosenPlayer:
			continue
		result = extension(nav, playref, event, infobar)
		newref, isAsync = result if isinstance(result, tuple) else (result, False)
		if isAsync:  # that extension starts the playback itself
			return result
		if newref.toString() != original:
			return eServiceReference("%d:%s" % (servicePlayer.chosen(playref), newref.toString().split(":", 1)[1]))
	return servicePlayer.apply(playref)


def playChosenPlayerInPiP(pip, ref):
	return ref and servicePlayer.apply(ref)


def togglePlayer(session, service, **kwargs):
	"""The entry of the channel list menu."""
	if servicePlayer.isIPTV(service):
		ref = eServiceReference(service.toString())  # the list moves its selection
		player = servicePlayer.toggle(ref)
		if session.nav.getCurrentlyPlayingServiceReference() == ref:
			session.nav.restartService()
		text = _("This service is now played with %s.") % ServicePlayer.PLAYERS[player]
	else:
		text = _("The player can only be chosen for IPTV services.")
	# the menu closes itself after this call, so the message opens after that
	messageTimer.callback[:] = [lambda: session.open(MessageBox, text, MessageBox.TYPE_INFO, timeout=4)]
	messageTimer.start(100, True)


if serviceext3 is not None and serviceext3.available():
	Navigation.playServiceExtensions.insert(0, playChosenPlayer)
	PictureInPicture.playServiceExtensions.append(playChosenPlayerInPiP)


def Plugins(**kwargs):
	plugins = [
		PluginDescriptor(name="FFPlayer (5002)", description=_("Settings of the FFmpeg based player"), where=PluginDescriptor.WHERE_PLUGINMENU, needsRestart=True, fnc=openSetup)
	]
	plugins += [PluginDescriptor(name=name, description=name, where=PluginDescriptor.WHERE_MOVIELIST, needsRestart=False, fnc=fnc) for name, fnc in moviePlayers()]
	# without another media player 4097 is FFPlayer too: there is nothing to switch to
	if serviceext3 is not None and serviceext3.available() and not serviceext3.takesOver4097():
		plugins.append(PluginDescriptor(name=_("Switch player: FFPlayer / GStreamer"), where=PluginDescriptor.WHERE_CHANNEL_CONTEXT_MENU, needsRestart=False, fnc=togglePlayer))
	return plugins
