from Components.ActionMap import ActionMap
from Components.config import config, ConfigSelection, ConfigSelectionNumber, ConfigYesNo, getConfigListEntry
from Components.ConfigList import ConfigListScreen
from Components.Label import Label
from Components.Sources.StaticText import StaticText
from Plugins.Plugin import PluginDescriptor
from Screens.Screen import Screen

# The service reads these by name, so they exist before the first playback.
config.misc.ext3_aac_swdec = ConfigSelection(default="0", choices=[("0", _("Off")), ("1", "AAC"), ("2", "AAC LATM"), ("3", "AAC + AAC LATM")])
config.misc.ext3_ac3_swdec = ConfigYesNo(default=False)
config.misc.ext3_eac3_swdec = ConfigYesNo(default=False)
config.misc.ext3_dts_swdec = ConfigYesNo(default=False)
config.misc.ext3_mp3_swdec = ConfigYesNo(default=False)
config.misc.ext3_wma_swdec = ConfigYesNo(default=False)
config.misc.ext3_downmix = ConfigYesNo(default=False)
config.misc.ext3_lpcm_injection = ConfigYesNo(default=False)
config.misc.ext3_no_pcm_resampling = ConfigYesNo(default=False)
config.misc.ext3_dts_ac3 = ConfigYesNo(default=False)
config.misc.ext3_truehd_ac3 = ConfigYesNo(default=False)
config.misc.ext3_dts_eac3 = ConfigYesNo(default=False)
config.misc.ext3_truehd_eac3 = ConfigYesNo(default=False)
# HE-AAC to AAC-LC: must be on, otherwise HE-AAC audio is always silent. Not in the settings screen.
config.misc.ext3_heaac_aaclc = ConfigYesNo(default=True)
config.misc.ext3_passthrough_fix = ConfigYesNo(default=False)
config.misc.ext3_passthrough_fix_delay = ConfigSelectionNumber(min=0, max=5000, stepwidth=100, default=0)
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
	(_("One connection for playback and recording"), config.recording.iptv_single_connection),
	(_("Write player log to /tmp/ffplayer.log"), config.misc.ext3_debug),
)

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


def Plugins(**kwargs):
	return [
		PluginDescriptor(name="FFPlayer (5002)", description=_("Settings of the FFmpeg based player"), where=PluginDescriptor.WHERE_PLUGINMENU, needsRestart=True, fnc=openSetup)
	]
