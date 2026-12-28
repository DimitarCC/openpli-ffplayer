AM_CPPFLAGS = \
	@PYTHON3_CFLAGS@ \
	-include Python.h \
	-I$(top_srcdir)/player/include

AM_CXXFLAGS = \
	-Wall \
	@ENIGMA2_CFLAGS@ \
	@DEPS_CFLAGS@

plugindir = $(libdir)/enigma2/python/Plugins/SystemPlugins/ServiceExt3

plugin_LTLIBRARIES = serviceext3.la

serviceext3_la_SOURCES = \
	serviceext3.cpp \
	serviceext3.h \
	sharedstream.cpp \
	sharedstream.h \
	pythonmodule.cpp

serviceext3_la_LDFLAGS = \
	-avoid-version \
	-module \
	-shared

serviceext3_la_LIBADD = \
	@DEPS_LIBS@ \
	@LIBDL_LIBS@
