%bcond_with     32bit

Name:           x264
Version:        20250815
Release:        1%{?dist}
Summary:        x264 video codec implementing the H.264 standard
Summary(ru):    Видеокодек x264, реализующий стандарт H.264
License:        GPL-2.0-or-later
URL:            https://www.videolan.org/developers/x264.html
Source0:        https://anduin.linuxfromscratch.org/BLFS/x264/x264-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  nasm >= 2.16.03

%description
x264 is a library for encoding video streams into the H.264/AVC format. It provides high compression efficiency and quality, supports multiple H.264 profiles/levels, and offers many options to tune the encoding process.

%description -l ru
x264 — это библиотека для кодирования видеопотоков в формат H.264/AVC. Она обеспечивает высокую степень сжатия и качество, поддерживает различные профили и уровни H.264, а также предлагает множество настроек кодирования.

%package devel
Summary:        Development files for x264 library
Summary(ru):    Файлы для разработки с использованием библиотеки x264
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
This subpackage contains development files for x264, including headers, the unversioned shared library symlink, and pkg-config metadata.

%description -l ru -n %{name}-devel
Этот подпакет содержит файлы для разработки x264: заголовочные файлы, неверсированный symlink на библиотеку и метаданные pkg-config.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir -pv build64
pushd build64
%configure64 \
    --enable-shared \
    --disable-cli
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
CC="gcc -m32" CXX="g++ -m32" \
%configure32 \
    --enable-shared \
    --disable-cli
%make_build
popd
%endif

%install
pushd build64
%make_install
popd

%if %{with 32bit}
pushd build32
%make_install
popd
%endif

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYING
%{_libdir}/libx264.so.*

%files -n %{name}-devel
%{_includedir}/x264.h
%{_includedir}/x264_config.h
%{_libdir}/libx264.so
%{_libdir}/pkgconfig/x264.pc

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Tue Jan 27 2026 NiceOS Team <niceos@ncsgp.ru> - 20250815-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
