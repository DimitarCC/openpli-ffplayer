AC_INIT([serviceext3], [1.0], [])
AM_INIT_AUTOMAKE([subdir-objects foreign dist-bzip2 no-define tar-pax])
AC_CONFIG_MACRO_DIR([m4])
LT_INIT

AC_PROG_CC
AC_PROG_CXX
AC_SYS_LARGEFILE
AM_PATH_PYTHON
AC_LANG(C++)

PKG_CHECK_MODULES(ENIGMA2, enigma2)
PKG_CHECK_MODULES(PYTHON3, python3)
PKG_CHECK_MODULES(DEPS, [glib-2.0 gio-2.0 sigc++-3.0 freetype2])
PKG_CHECK_MODULES(FFMPEG, [libavformat libavcodec libavutil libswresample libswscale])

AC_CHECK_LIB([dl], [dlopen], [LIBDL_LIBS="-ldl"], [LIBDL_LIBS=""])
AC_SUBST(LIBDL_LIBS)

AC_DEFINE([DEBUG])

AC_CONFIG_FILES([
Makefile
player/Makefile
serviceext3/Makefile
plugin/Makefile
])
AC_OUTPUT
