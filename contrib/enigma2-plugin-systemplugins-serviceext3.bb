SUMMARY = "FFmpeg based player (service type 5002) for enigma2"
DESCRIPTION = "Plays service type 5002 with FFmpeg demuxing and the hardware decoders of the receiver"
AUTHOR = "Dimitar Tsenev"
LICENSE = "GPL-2.0-only"
LIC_FILES_CHKSUM = "file://COPYING;md5=eb723b61539feef013de476e68b5c50a"

PACKAGE_ARCH = "${MACHINE_ARCH}"

DEPENDS = "enigma2 ffmpeg glib-2.0 libsigc++-3 freetype libdvbsi++ python3"
RDEPENDS:${PN} = "enigma2"

SRC_URI = "git://github.com/DimitarCC/openpli-ffplayer.git;branch=main;protocol=https"
SRCREV = "${AUTOREV}"

inherit autotools gitpkgv pkgconfig python3-compileall

PV = "1.0+git"
PKGV = "1.0+git${GITPKGV}"

FILES:${PN} = "\
	${bindir}/enigma2_ext3host \
	${bindir}/enigma2_exteplayer3 \
	${libdir}/enigma2/libenigma2_ext3player.so \
	${libdir}/enigma2/python/Plugins/SystemPlugins/ServiceExt3/ \
	"

FILES:${PN}-dev = "\
	${libdir}/enigma2/*.la \
	${libdir}/enigma2/python/Plugins/SystemPlugins/ServiceExt3/*.la \
	"

# the module is loaded with dlopen() by its full name, it is not a development symlink
INSANE_SKIP:${PN} += "dev-so"

# the service links /usr/bin/exteplayer3 to its script when there is no exteplayer3: the link goes with the package
pkg_postrm:${PN}() {
	if [ "$(readlink $D/usr/bin/exteplayer3)" = "${bindir}/enigma2_exteplayer3" ]; then
		rm -f $D/usr/bin/exteplayer3
	fi
}
