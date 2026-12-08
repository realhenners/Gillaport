# Binary repackaging of the baseline release layout (build_packages.sh rpm).
Name:           gillaport
Version:        @VERSION@
Release:        1
Summary:        Play Meta Quest games on PC VR
License:        GPL-3.0-or-later
URL:            https://github.com/realhenners/Gillaport
ExclusiveArch:  x86_64
# Everything beyond glibc and the desktop session is bundled in /opt/gillaport;
# automatic dependency/provide scanning would export the bundled libraries.
AutoReqProv:    no
# Library capabilities, not package names: they resolve on Fedora and openSUSE.
Requires:       libc.so.6(GLIBC_2.35)(64bit)
Requires:       libgcc_s.so.1()(64bit)
Recommends:     libvulkan.so.1()(64bit)
Recommends:     libsecret-1.so.0()(64bit)
Recommends:     libfontconfig.so.1()(64bit)
%global debug_package %{nil}
%global __strip /bin/true
%global __brp_check_rpaths %{nil}

%description
Gillaport runs Meta Quest games on a PC VR headset through OpenXR. Every library
it needs beyond glibc, the Vulkan loader and the desktop session is bundled in
/opt/gillaport.

%install
cp -a %{stage}/. %{buildroot}/

%files
/opt/gillaport
/usr/bin/gillaport
/usr/share/applications/io.github.realhenners.Gillaport.desktop
/usr/share/icons/hicolor/scalable/apps/io.github.realhenners.Gillaport.svg
/usr/share/metainfo/io.github.realhenners.Gillaport.metainfo.xml
