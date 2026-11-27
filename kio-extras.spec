#define git 20240218
%define gitbranch release/24.02
%define gitbranchd %(echo %{gitbranch} |sed -e "s,/,-,g")
%define major %(echo %{version} |cut -d. -f1)
%define stable %([ "`echo %{version} |cut -d. -f3`" -ge 80 ] && echo -n un; echo -n stable)
%define plasmaver %(echo %{version} |cut -d. -f1-3)

Name: kio-extras
Version:	26.08.3
Release:	%{?git:0.%{git}.}2
%if 0%{?git:1}
Source0:	https://invent.kde.org/network/kio-extras/-/archive/%{gitbranch}/kio-extras-%{gitbranchd}.tar.bz2#/kio-extras-%{git}.tar.bz2
%else
Source0:	https://download.kde.org/%{stable}/release-service/%{version}/src/kio-extras-%{version}.tar.xz
%endif
Source1000: %{name}.rpmlintrc
# https://bugzilla.samba.org/show_bug.cgi?id=12466
Patch1: kio-extras-smb_anon.patch
Patch2: kio-extras-libproxy-header-location.patch
Summary: KDE 6 I/O Extras
URL: https://kde.org/
License: GPL
Group: System/Libraries

# Common workers, KCMs and thumbnailers. KF6I18n and KF6Config come
# in with the KIO and KCM build dependencies. Archive does not.
BuildRequires: gperf
BuildRequires: pkgconfig(shared-mime-info)
BuildRequires: cmake(ECM)
BuildRequires: cmake(KF6Archive)
BuildRequires: cmake(KF6ConfigWidgets)
BuildRequires: cmake(KF6CoreAddons)
BuildRequires: cmake(KF6DBusAddons)
BuildRequires: cmake(KF6DocTools)
BuildRequires: cmake(KF6IconThemes)
BuildRequires: cmake(KF6KCMUtils)
BuildRequires: cmake(KF6KIO)
BuildRequires: cmake(KF6Pty)
BuildRequires: cmake(KF6Solid)
BuildRequires: cmake(KF6SyntaxHighlighting)
BuildRequires: cmake(KF6TextWidgets)
BuildRequires: cmake(Qt6Core)
BuildRequires: cmake(Qt6Core5Compat)
BuildRequires: cmake(Qt6DBus)
BuildRequires: cmake(Qt6Gui)
BuildRequires: cmake(Qt6Network)
BuildRequires: cmake(Qt6Svg)
BuildRequires: cmake(Qt6Test)
BuildRequires: cmake(Qt6Widgets)
# JPEG thumbnails
BuildRequires: cmake(KExiv2Qt6)
BuildRequires: pkgconfig(exiv2)
# Activities and recentlyused:/
BuildRequires: cmake(Qt6Sql)
BuildRequires: cmake(PlasmaActivities)
BuildRequires: cmake(PlasmaActivitiesStats)
# Proxy KCM / WPAD detection
BuildRequires: cmake(Qt6Concurrent)
BuildRequires: cmake(KF6Notifications)
BuildRequires: pkgconfig(libproxy-1.0)
# SFTP
BuildRequires: pkgconfig(libssh) >= 0.8.6
BuildRequires: cmake(QCoro6)
# SMB
BuildRequires: pkgconfig(smbclient)
BuildRequires: cmake(KF6DNSSD)
BuildRequires: cmake(KDSoapWSDiscoveryClient)
BuildRequires: kdsoap-qt6-devel
# MTP
BuildRequires: pkgconfig(libmtp)
# NFS
BuildRequires: pkgconfig(libtirpc)
# AFC (Apple devices)
BuildRequires: pkgconfig(libimobiledevice-1.0)
BuildRequires: pkgconfig(libplist-2.0)
# Optional thumbnailers
BuildRequires: pkgconfig(OpenEXR)
BuildRequires: pkgconfig(taglib)
BuildRequires: pkgconfig(libappimage)
# X11 cursor thumbnails. FindX11 only builds this when the headers are present.
BuildRequires: pkgconfig(xcursor)

Requires: %{mklibname kioarchive6} = %{EVRD}
Requires: kf6-kio
# Installed by default, removable without dropping the basic workers.
Recommends: %{name}-afc = %{EVRD}
Recommends: %{name}-mtp = %{EVRD}
Recommends: %{name}-nfs = %{EVRD}
Recommends: %{name}-sftp = %{EVRD}
Recommends: %{name}-smb = %{EVRD}
Recommends: %{name}-thumbnail-appimage = %{EVRD}
Recommends: %{name}-thumbnail-audio = %{EVRD}
Recommends: %{name}-thumbnail-cursor = %{EVRD}
Recommends: %{name}-thumbnail-exr = %{EVRD}
%define kioarchive_devel %{mklibname -d kioarchive6}

%rename plasma6-kio-extras

BuildSystem:	cmake
BuildOption:	-DKDE_INSTALL_USE_QT_SYS_PATHS:BOOL=ON

%description
KDE 6 I/O extras for a normal desktop: archive and compressed-file
workers, fish, info, man, filename search, recent documents, activities,
the thumbnail framework and the common thumbnailers, plus the network,
proxy, trash and web-shortcut settings.

Workers and thumbnailers with specialized dependencies are subpackages
recommended from here. A default install still pulls them in, and each
one can be removed on its own.

%package afc
Summary: Apple device access for KIO
Group: System/Libraries
Requires: %{name} = %{EVRD}

%description afc
KIO worker for Apple mobile devices (AFC, Apple File Conduit).

%package mtp
Summary: MTP device access for KIO
Group: System/Libraries
Requires: %{name} = %{EVRD}

%description mtp
KIO worker for phones and media players that speak MTP.

%package nfs
Summary: NFS access for KIO
Group: System/Libraries
Requires: %{name} = %{EVRD}

%description nfs
KIO worker for NFS shares.

%package sftp
Summary: SFTP access for KIO
Group: System/Libraries
Requires: %{name} = %{EVRD}

%description sftp
KIO worker for SFTP. fish:/ remains available from the main package.

%package smb
Summary: SMB network share access for KIO
Group: System/Libraries
Requires: %{name} = %{EVRD}

%description smb
KIO worker for SMB shares, including discovery and the share notifier.

%package thumbnail-appimage
Summary: AppImage thumbnails for KIO
Group: System/Libraries
Requires: %{name} = %{EVRD}

%description thumbnail-appimage
Thumbnailer for AppImage files.

%package thumbnail-audio
Summary: Audio file thumbnails for KIO
Group: System/Libraries
Requires: %{name} = %{EVRD}

%description thumbnail-audio
Thumbnailer for audio files.

%package thumbnail-cursor
Summary: X11 cursor thumbnails for KIO
Group: System/Libraries
Requires: %{name} = %{EVRD}

%description thumbnail-cursor
Thumbnailer for X11 cursor files. A Wayland-only install can remove
this package without losing the other thumbnailers.

%package thumbnail-exr
Summary: OpenEXR thumbnails for KIO
Group: System/Libraries
Requires: %{name} = %{EVRD}

%description thumbnail-exr
Thumbnailer for OpenEXR images.

%libpackage kioarchive6 6

%package -n %{kioarchive_devel}
Summary: Development files for the KIO Archive library
Group: Development/KDE and Qt
Requires: %{mklibname kioarchive6} = %{EVRD}

%description -n %{kioarchive_devel}
Development files for the KIO Archive library

%install -a
# find_lang puts every catalog in %{name}.lang, and each translated
# kioworker6 handbook is one directory. Split the optional workers out
# so their translations and handbooks follow the plugin.
python3 - %{buildroot} %{name}.lang %{name} <<'PY'
import os, sys
buildroot, langpath, pkg = sys.argv[1:]
catalogs = {
    "kio6_afc.mo": "afc",
    "kio6_mtp.mo": "mtp",
    "kio6_nfs.mo": "nfs",
    "kio6_sftp.mo": "sftp",
    "kio6_smb.mo": "smb",
}
handbooks = {"nfs": "nfs", "sftp": "sftp", "smb": "smb"}
parts = ("afc", "mtp", "nfs", "sftp", "smb")
out = {part: [] for part in parts}
main = []
with open(langpath) as langfile:
    lines = [line.rstrip("\n") for line in langfile if line.strip()]
for line in lines:
    path = line.rsplit(" ", 1)[-1]
    base = os.path.basename(path)
    if base in catalogs:
        out[catalogs[base]].append(line)
        continue
    root = os.path.join(buildroot, path.lstrip("/"))
    if base == "kioworker6" and os.path.isdir(root):
        prefix = line[:-len(path)]
        main.append(prefix + "%%dir " + path)
        for name in sorted(os.listdir(root)):
            entry = prefix + path + "/" + name
            if name in handbooks:
                out[handbooks[name]].append(entry)
            else:
                main.append(entry)
        continue
    main.append(line)
with open(langpath, "w") as langfile:
    langfile.write("".join(line + "\n" for line in main))
for part in parts:
    with open("%%s-%%s.lang" %% (pkg, part), "w") as langfile:
        langfile.write("".join(line + "\n" for line in out[part]))
PY

%files -f %{name}.lang
%{_datadir}/qlogging-categories6/kio-extras.categories
%{_datadir}/qlogging-categories6/kio-extras.renamecategories
%{_qtdir}/plugins/kf6/kio/activities.so
%{_qtdir}/plugins/kf6/kio/archive.so
%{_qtdir}/plugins/kf6/kio/filter.so
%{_qtdir}/plugins/kf6/kio/fish.so
%{_qtdir}/plugins/kf6/kio/info.so
%{_qtdir}/plugins/kf6/kio/kio_filenamesearch.so
%{_qtdir}/plugins/kf6/kio/man.so
%{_qtdir}/plugins/kf6/kio/recentlyused.so
%{_qtdir}/plugins/kf6/kio/thumbnail.so
%{_qtdir}/plugins/kf6/kded/filenamesearchmodule.so
%{_qtdir}/plugins/kf6/kded/wpad_detector.so
%{_qtdir}/plugins/kf6/kfileitemaction/forgetfileitemaction.so
%{_qtdir}/plugins/kf6/kfileitemaction/kactivitymanagerd_fileitem_linking_plugin.so
%dir %{_qtdir}/plugins/kf6/thumbcreator
%{_qtdir}/plugins/kf6/thumbcreator/comicbookthumbnail.so
%{_qtdir}/plugins/kf6/thumbcreator/directorythumbnail.so
%{_qtdir}/plugins/kf6/thumbcreator/djvuthumbnail.so
%{_qtdir}/plugins/kf6/thumbcreator/ebookthumbnail.so
%{_qtdir}/plugins/kf6/thumbcreator/imagethumbnail.so
%{_qtdir}/plugins/kf6/thumbcreator/jpegthumbnail.so
%{_qtdir}/plugins/kf6/thumbcreator/kraorathumbnail.so
%{_qtdir}/plugins/kf6/thumbcreator/opendocumentthumbnail.so
%{_qtdir}/plugins/kf6/thumbcreator/svgthumbnail.so
%{_qtdir}/plugins/kf6/thumbcreator/textthumbnail.so
%{_qtdir}/plugins/kf6/thumbcreator/windowsexethumbnail.so
%{_qtdir}/plugins/kf6/thumbcreator/windowsimagethumbnail.so
%{_qtdir}/plugins/kcm_trash.so
%{_qtdir}/plugins/plasma/kcms/systemsettings_qwidgets/kcm_netpref.so
%{_qtdir}/plugins/plasma/kcms/systemsettings_qwidgets/kcm_proxy.so
%{_qtdir}/plugins/plasma/kcms/systemsettings_qwidgets/kcm_webshortcuts.so
%{_datadir}/applications/kcm_netpref.desktop
%{_datadir}/applications/kcm_proxy.desktop
%{_datadir}/applications/kcm_trash.desktop
%{_datadir}/applications/kcm_webshortcuts.desktop
%{_datadir}/config.kcfg/jpegcreatorsettings5.kcfg
%{_datadir}/kio_filenamesearch
%{_datadir}/kio_info
%dir %{_datadir}/remoteview
%{_libdir}/libexec/wpad-detector-helper

%files afc -f %{name}-afc.lang
%{_qtdir}/plugins/kf6/kio/afc.so
%{_datadir}/remoteview/afc-network.desktop
%{_datadir}/solid/actions/solid_afc.desktop

%files mtp -f %{name}-mtp.lang
%{_qtdir}/plugins/kf6/kio/mtp.so
%{_qtdir}/plugins/kf6/kiod/kmtpd.so
%{_datadir}/dbus-1/services/org.kde.kmtpd5.service
%{_datadir}/konqueror/dirtree/remote/mtp-network.desktop
%{_datadir}/remoteview/mtp-network.desktop
%{_datadir}/solid/actions/solid_mtp.desktop

%files nfs -f %{name}-nfs.lang
%{_qtdir}/plugins/kf6/kio/nfs.so

%files sftp -f %{name}-sftp.lang
%{_qtdir}/plugins/kf6/kio/sftp.so

%files smb -f %{name}-smb.lang
%{_qtdir}/plugins/kf6/kio/smb.so
%{_qtdir}/plugins/kf6/kded/smbwatcher.so
%{_libdir}/libexec/kf6/smbnotifier
%{_datadir}/konqueror/dirtree/remote/smb-network.desktop
%{_datadir}/mime/packages/org.kde.kio.smb.xml
%{_datadir}/remoteview/smb-network.desktop

%files thumbnail-appimage
%{_qtdir}/plugins/kf6/thumbcreator/appimagethumbnail.so

%files thumbnail-audio
%{_qtdir}/plugins/kf6/thumbcreator/audiothumbnail.so

%files thumbnail-cursor
%{_qtdir}/plugins/kf6/thumbcreator/cursorthumbnail.so

%files thumbnail-exr
%{_qtdir}/plugins/kf6/thumbcreator/exrthumbnail.so

%files -n %{kioarchive_devel}
%{_includedir}/KioArchive6
%{_libdir}/cmake/KioArchive6
