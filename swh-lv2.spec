#global _empty_manifest_terminate_build 0

Summary:    SWH LV2 plugins converted from LADSPA
Name:       swh-lv2
Version:    1.0.16
Release:    3
License:    GPL-3.0-or-later
Group:      Sound
Url:        https://github.com/swh/lv2
#Source0:    http://plugin.org.uk/lv2/%%{name}-%%{version}.tar.gz
Source0:    https://github.com/swh/lv2/archive/refs/tags/v%{version}/lv2-%{version}.tar.gz
Patch0:	swh-lv2-1.0.16-properly-tag-sidechain-inputs.patch
Patch1:	swh-lv2-1.0.16-fix-segfaults-in-some-plugins.patch
Patch2:	swh-lv2-1.0.16-fix-allocation-bug.patch
Patch3:	swh-lv2-1.0.16-activate-stores-instance_data.patch
BuildRequires:	make
BuildRequires:	xsltproc
BuildRequires:	ladspa-devel
BuildRequires:	pkgconfig(fftw3)
BuildRequires:	pkgconfig(lv2)
Requires:   lv2

%description
This is an early experimental port of my LADSPA plugins to the LV2
specification, c.f. https://lv2plug.in/ . It's still quite early days, but
most things should work as well or not as they did in LADSPA.

%files
%doc README
%{_libdir}/lv2/*

#-----------------------------------------------------------------------------

%prep
%autosetup -p1 -n lv2-%{version}


%build
%set_build_flags
%make LDFLAGS="-lm"


%install
make install-system \
    PREFIX=%{buildroot} \
    INSTALL_DIR=%{buildroot}%{_libdir}/lv2


#chmod 644 %%{buildroot}%%{_libdir}/lv2/*/*.ttl
