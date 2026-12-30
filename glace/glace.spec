%global commit 363715931c6895b241e298d0e4a6b46635dff370
%global shortcommit %(c=%{commit}; echo ${c:0:7})

Name:       glace
Version:    0.1^20260616git%{shortcommit}
Release:    1%{?dist}
Summary:    Library for managing Wayland clients
License:    AGPL-3.0-or-later
URL:        https://github.com/Fabric-Development/glace
Source0:    %{url}/archive/%{commit}/glace-%{commit}.tar.gz

BuildRequires: meson
BuildRequires: gcc
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gtk+-3.0)
BuildRequires: pkgconfig(gdk-wayland-3.0)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-scanner)
BuildRequires: gobject-introspection-devel
BuildRequires: vala

%description
GObject library to manage Wayland clients and capture window previews.

%package devel
Summary:    Development files for %{name}
Requires:   %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers and development files for %{name}.

%prep
%autosetup -n glace-%{commit}
# Don't tune the binary for the build server's CPU
sed -i "s/, '-march=native'//" glace/meson.build

%build
%meson
%meson_build

%install
%meson_install

%files
%license LICENSE
%{_libdir}/libglace.so
%{_libdir}/girepository-1.0/Glace-0.1.typelib

%files devel
%{_includedir}/glace/
%{_libdir}/pkgconfig/glace.pc
%{_datadir}/gir-1.0/Glace-0.1.gir
%{_datadir}/vala/vapi/Glace-0.1.vapi
%{_datadir}/vala/vapi/Glace-0.1.deps
