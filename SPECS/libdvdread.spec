%global abi 8
%bcond_with     32bit


Name:           libdvdread
Version:        6.1.3
Release:        1%{?dist}
Summary:        Library for reading DVD-Video discs (based on Ogle code)
Summary(ru):    Библиотека для чтения DVD-Video дисков (на основе кода Ogle)

# RU: msvc/contrib/dirent/dirent.c — HPND-Kevlin-Henney, но не включается в сборку.
# EN: msvc/contrib/dirent/dirent.c is HPND-Kevlin-Henney, but it is not included in the build.
# RU: src/logger.c и некоторые другие файлы — LGPL-2.1-or-later.
# EN: src/logger.c and a few other files are LGPL-2.1-or-later.
# RU: часть src/md5.c — LicenseRef-Fedora-Public-Domain.
# EN: part of src/md5.c is LicenseRef-Fedora-Public-Domain.
# RU: src/dvdread/nav_types.h и src/nav_print.c — GPL-2.0-only или GPL-3.0-only (без "or later").
# EN: src/dvdread/nav_types.h and src/nav_print.c are GPL-2.0-only or GPL-3.0-only (no later versions).
License:        GPL-2.0-or-later AND LGPL-2.1-or-later AND (GPL-2.0-only OR GPL-3.0-only) AND LicenseRef-Fedora-Public-Domain
URL:            https://www.videolan.org/developers/libdvdnav.html
Source0:        https://download.videolan.org/pub/videolan/libdvdread/%{version}/libdvdread-%{version}.tar.bz2

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  gnupg2
BuildRequires:  make
BuildRequires:  pkgconfig

Provides:       bundled(md5-gcc)

%description
libdvdread provides a simple foundation for reading DVD video disks. It provides the functionality that is required to access many DVDs.

%description -l ru
libdvdread предоставляет простую основу для чтения DVD-Video дисков. Библиотека обеспечивает функциональность, необходимую для доступа ко многим DVD.

%package        devel
Summary:        Development files for libdvdread
Summary(ru):    Файлы для разработки с libdvdread
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig

%description -n %{name}-devel
libdvdread provides a simple foundation for reading DVD video disks. It provides the functionality that is required to access many DVDs.

This package contains development files for libdvdread.

%description -l ru -n %{name}-devel
libdvdread предоставляет простую основу для чтения DVD-Video дисков и функциональность, необходимую для доступа ко многим DVD.

Пакет содержит файлы для разработки libdvdread.

%if %{with 32bit}
%package_32bit
%endif


%prep
%autosetup

%build
mkdir -pv build64
pushd build64
%configure64 --disable-static  --docdir=/usr/share/doc/libdvdread-%{version}
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 --disable-static
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

rm -f %{buildroot}%{_libdir}/libdvdread.la
rm -f %{buildroot}/usr/lib32/libdvdread.la
rm -f %{buildroot}%{_pkgdocdir}/COPYING

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYING
%doc AUTHORS NEWS README.md
%{_libdir}/libdvdread.so.%{abi}*

%files devel
%doc %{_pkgdocdir}
%{_includedir}/dvdread
%{_libdir}/libdvdread.so
%{_libdir}/pkgconfig/dvdread.pc

%if %{with 32bit}
%files_32bit
%endif


%changelog
* Sat Jan 31 2026 NiceOS Team <niceos@ncsgp.ru> - 6.1.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
