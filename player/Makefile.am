AUTOMAKE_OPTIONS = subdir-objects

# the player of exteplayer3 as a module, loaded for every 5002 playback (see include/ext3player.h)
playerdir = $(libdir)/enigma2
player_LTLIBRARIES = libenigma2_ext3player.la

libenigma2_ext3player_la_SOURCES = \
	main/ext3_main.c \
	main/ext3_record.c \
	container/container.c \
	container/container_ffmpeg.c \
	manager/manager.c \
	manager/audio.c \
	manager/video.c \
	manager/subtitle.c \
	output/output_subtitle.c \
	output/output.c \
	output/linuxdvb_buffering.c \
	output/graphic_subtitle.c \
	output/hisi_ao.c \
	output/hisi_avplay.c \
	output/bcm_ao.c \
	output/linuxdvb_mipsel.c \
	output/writer/common/pes.c \
	output/writer/common/misc.c \
	output/writer/common/writer.c \
	output/writer/mipsel/writer.c \
	output/writer/mipsel/aac.c \
	output/writer/mipsel/ac3.c \
	output/writer/mipsel/bcma.c \
	output/writer/mipsel/mp3.c \
	output/writer/mipsel/pcm.c \
	output/writer/mipsel/lpcm.c \
	output/writer/mipsel/dts.c \
	output/writer/mipsel/amr.c \
	output/writer/mipsel/h265.c \
	output/writer/mipsel/h264.c \
	output/writer/mipsel/mjpeg.c \
	output/writer/mipsel/mpeg2.c \
	output/writer/mipsel/mpeg4.c \
	output/writer/mipsel/divx3.c \
	output/writer/mipsel/vp.c \
	output/writer/mipsel/wmv.c \
	output/writer/mipsel/vc1.c \
	playback/playback.c \
	tools/ca_bundle.c \
	tools/debug.c \
	tools/hevc_hdr.c \
	tools/pcm_export.c \
	tools/strbuffer.c \
	external/ffmpeg/src/bitstream.c \
	external/ffmpeg/src/latmenc.c \
	external/ffmpeg/src/mpeg4audio.c \
	external/ffmpeg/src/xiph.c \
	external/plugins/src/png.c

libenigma2_ext3player_la_CPPFLAGS = \
	-I$(srcdir)/include \
	-I$(srcdir)/external \
	-DEXT3_BUILDING_PLAYER \
	-include $(srcdir)/include/ext3_defs.h \
	$(FFMPEG_CFLAGS)

libenigma2_ext3player_la_CFLAGS = -fexceptions -fvisibility=hidden -Wno-unused-parameter -Wno-unused-but-set-variable -Wno-unused-function

libenigma2_ext3player_la_LDFLAGS = -module -avoid-version -shared -Wl,-Bsymbolic
libenigma2_ext3player_la_LIBADD = $(FFMPEG_LIBS) -lpthread -lm $(LIBDL_LIBS)

# the process that runs one playback of the module (see main/ext3_host.c): a playback that does not end is a signal
bin_PROGRAMS = enigma2_ext3host

enigma2_ext3host_SOURCES = main/ext3_host.c
enigma2_ext3host_CPPFLAGS = -I$(srcdir)/include
enigma2_ext3host_LDADD = -lpthread $(LIBDL_LIBS)

# exteplayer3 for the plugins that start the binary: a script that runs the host (the service links /usr/bin/exteplayer3
# to it when there is no exteplayer3)
bin_SCRIPTS = enigma2_exteplayer3
CLEANFILES = enigma2_exteplayer3
enigma2_exteplayer3: $(srcdir)/main/enigma2_exteplayer3.in Makefile
	$(AM_V_GEN)sed -e 's|@bindir@|$(bindir)|' -e 's|@libdir@|$(libdir)|' $(srcdir)/main/enigma2_exteplayer3.in > $@ && chmod +x $@

EXTRA_DIST = \
	LICENSE \
	main/enigma2_exteplayer3.in \
	include/ext3_host_wire.h \
	container/buff_ffmpeg.c \
	container/cc_data.c \
	container/cc_ffmpeg.c \
	container/drm_key_ffmpeg.c \
	container/flv2mpeg4_ffmpeg.c \
	container/lead_limit.c \
	container/live_preroll.c \
	container/mpeg4p2_ffmpeg.c \
	container/output_pacing.c \
	container/wrapped_ffmpeg.c \
	external/ffmpeg/get_bits.h \
	external/ffmpeg/latmenc.h \
	external/ffmpeg/mathops.h \
	external/ffmpeg/mpeg4audio.h \
	external/ffmpeg/put_bits.h \
	external/ffmpeg/xiph.h \
	external/plugins/png.h \
	include/aac.h \
	include/avcc.h \
	include/bcm_ao.h \
	include/bcm_ioctls.h \
	include/ca_bundle.h \
	include/common.h \
	include/container.h \
	include/debug.h \
	include/drm_key16.h \
	include/ext3_defs.h \
	include/ext3player.h \
	include/ffmpeg_metadata.h \
	include/hevc_hdr.h \
	include/hisi_ao.h \
	include/hisi_avplay.h \
	include/manager.h \
	include/misc.h \
	include/output.h \
	include/pcm.h \
	include/pcm_export.h \
	include/pes.h \
	include/playback.h \
	include/pts_clock.h \
	include/rec_teletext.h \
	include/rec_timeline.h \
	include/stm_ioctls.h \
	include/strbuffer.h \
	include/version.h \
	include/writer.h \
	output/writer/mipsel/dts_frame.h
