# TODO: help_pdf? BR: docbook-style-xsl-nons fop pdftotext xsltproc pdfoutline (the last missing in PLD)
Summary:	Graphics file browser utility
Summary(hu.UTF-8):	Képfájl-böngésző eszköz
Summary(pl.UTF-8):	Narzędzie do przeglądania plików graficznych
Name:		geeqie
Version:	3.4
Release:	2
License:	GPL v2+
Group:		X11/Applications/Graphics
#Source0Download: https://github.com/BestImageViewer/geeqie/releases
Source0:	https://github.com/BestImageViewer/geeqie/releases/download/v%{version}/%{name}-%{version}.tar.xz
# Source0-md5:	45ab6c61eb8a82748fa5c10d9f616009
Patch0:		geeqie-desktop.patch
URL:		http://www.geeqie.org/
BuildRequires:	Imath-devel >= 3.0.0
BuildRequires:	OpenEXR-devel >= 3.0.0
BuildRequires:	cfitsio-devel
BuildRequires:	djvulibre-devel >= 3.5.27
# to enable PDF preview feature
BuildRequires:	evince
BuildRequires:	exiv2-devel >= 0.18
BuildRequires:	ffmpegthumbnailer-devel >= 2.1.0
BuildRequires:	gdk-pixbuf2-devel >= 2
BuildRequires:	gettext-tools
BuildRequires:	glib2-devel >= 1:2.66
BuildRequires:	gtk4-devel >= 4.18
BuildRequires:	lcms2-devel >= 2.0
BuildRequires:	libarchive-devel >= 3.4.0
BuildRequires:	libheif-devel >= 1.3.2
BuildRequires:	libjpeg-devel
BuildRequires:	libjxl-devel >= 0.3.7
BuildRequires:	libpng-devel
BuildRequires:	libraw-devel >= 0.20
BuildRequires:	libshumate-devel >= 1.5.0
BuildRequires:	libspelling-devel
BuildRequires:	libstdc++-devel >= 6:7
BuildRequires:	libtiff-devel >= 4
BuildRequires:	libwebp-devel >= 0.6.1
# 5.3 or 5.4
BuildRequires:	lua-devel >= 5.3
BuildRequires:	meson >= 1.3.2
BuildRequires:	ninja >= 1.5
BuildRequires:	openjpeg2-devel >= 2.3.0
BuildRequires:	pandoc
BuildRequires:	pango-devel >= 1:1.46
BuildRequires:	pkgconfig
BuildRequires:	poppler-glib-devel >= 0.62
BuildRequires:	python3 >= 1:3
BuildRequires:	rpmbuild(macros) >= 2.042
BuildRequires:	tar >= 1:1.22
BuildRequires:	xxd
BuildRequires:	xz
BuildRequires:	yelp-tools
Requires:	desktop-file-utils
Requires:	djvulibre%{?_isa} >= 3.5.27
Requires:	exiv2-libs%{?_isa} >= 0.18
Requires:	ffmpegthumbnailer%{?_isa} >= 2.1.0
Requires:	glib2%{?_isa} >= 1:2.66
Requires:	gtk4%{?_isa} >= 4.18
Requires:	lcms2%{?_isa} >= 2.0
Requires:	libarchive%{?_isa} >= 3.4.0
Requires:	libheif%{?_isa} >= 1.3.2
# jpegtran for geeqie-rotate plugin
Requires:	libjpeg-progs
Requires:	libjxl%{?_isa} >= 0.3.7
Requires:	libraw%{?_isa} >= 0.20
Requires:	libshumate%{?_isa} >= 1.5.0
Requires:	libwebp%{?_isa} >= 0.6.1
Requires:	openjpeg2%{?_isa} >= 2.3.0
Requires:	pango%{?_isa} >= 1:1.46
Requires:	poppler-glib%{?_isa} >= 0.62
Suggests:	bash-completion-geeqie = %{version}-%{release}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		specflags_ia32		-fomit-frame-pointer

%description
Geeqie is a browser for graphics files. Offering single click viewing
of your graphics files. Includes thumbnail view, zoom and filtering
features. And external editor support.

%description -l fr.UTF-8
Geeqie est un explorateur de fichiers graphiques. Il permet d'un
simple clic l'affichage de vos fichiers graphiques. Les capacités
suivantes sont incluses: vue d'imagettes, zoom, filtres et support
d'éditeurs externes.

%description -l hu.UTF-8
Geeqie egy böngésző, amellyel a grafikus fájlokat tudod kezelni.
Egyszeri kattintásra megnézheted a képfájljaidat. Kicsinyített nézet,
zoom és szűrő eszközök is található, és külső szerkesztő támogatása.

%description -l pl.UTF-8
Geeqie jest przeglądarką plików graficznych. Możesz przeglądać swoje
pliki graficzne jednym kliknięciem myszy. Zawiera widok miniatur, zoom
i opcje filtrowania, jak również wsparcie dla zewnętrznego edytora.

%package -n bash-completion-geeqie
Summary:	Bash completion for geeqie
Summary(pl.UTF-8):	Dopełnianie parametrów geeqie dla powłoki Bash
Group:		Applications/Shells
Requires:	%{name} = %{version}-%{release}
Requires:	bash-completion >= 1:2.0
BuildArch:	noarch

%description -n bash-completion-geeqie
Bash completion for geeqie.

%description -n bash-completion-geeqie -l pl.UTF-8
Dopełnianie parametrów geeqie dla powłoki Bash.

%prep
%setup -q
%patch -P0 -p1

%build
%{__sed} -i '1s,%{_bindir}/awk,/bin/awk,' \
	data/plugins/geocode-parameters/geocode-parameters.awk

%meson \
	-Darchive=enabled \
	-Dcms=enabled \
	-Ddoxygen=enabled \
	-Ddjvu=enabled \
	-Dexecinfo=enabled \
	-Dexiv2=enabled \
	-Dexr=enabled \
	-Dfits=enabled \
	-Dgit=disabled \
	-Dgps_map=enabled \
	-Dgq_bindir=%{_libexecdir}/%{name} \
	-Dheif=enabled \
	-Dhelp_pdf=disabled \
	-Dhelp_pdf_stylesheet=/usr/share/sgml/docbook/xsl-nons-stylesheets/fo/docbook.xsl \
	-Dj2k=enabled \
	-Djpeg=enabled \
	-Djpegxl=enabled \
	-Dlibraw=enabled \
	-Dlua=enabled \
	-Dnpy=enabled \
	-Dpandoc=enabled \
	-Dpdf=enabled \
	-Dspell=enabled \
	-Dtiff=enabled \
	-Dvideometadata=enabled \
	-Dvideothumbnailer=enabled \
	-Dwebp=enabled \
	-Dyelp_build=enabled

%meson_build

cd build/doc/html
ln -sf GuideIndex.html index.html

%install
rm -rf $RPM_BUILD_ROOT

%meson_install

%{__rm} -r $RPM_BUILD_ROOT%{_datadir}/%{name}/{applications,org.geeqie.template.desktop}
%{__rm} -r $RPM_BUILD_ROOT%{_docdir}/%{name}

%find_lang %{name}

%post
%update_desktop_database

%postun
%update_desktop_database

%clean
rm -rf $RPM_BUILD_ROOT

%files -f %{name}.lang
%defattr(644,root,root,755)
%doc NEWS README.md build/doc/html
%attr(755,root,root) %{_bindir}/geeqie
%{_mandir}/man1/geeqie.1*
%{_desktopdir}/org.geeqie.Geeqie.desktop
%{_iconsdir}/hicolor/scalable/apps/geeqie.svg
%{_iconsdir}/hicolor/scalable/apps/org.geeqie.Geeqie.svg
%dir %{_libexecdir}/%{name}
%attr(755,root,root) %{_libexecdir}/%{name}/downsize
%attr(755,root,root) %{_libexecdir}/%{name}/geeqie-camera-import
%attr(755,root,root) %{_libexecdir}/%{name}/geeqie-camera-import-hook-script
%attr(755,root,root) %{_libexecdir}/%{name}/geeqie-convert-image.sh
%attr(755,root,root) %{_libexecdir}/%{name}/geeqie-export-jpeg
%attr(755,root,root) %{_libexecdir}/%{name}/geeqie-random-image
%attr(755,root,root) %{_libexecdir}/%{name}/geeqie-resize-image
%attr(755,root,root) %{_libexecdir}/%{name}/geeqie-rotate
%attr(755,root,root) %{_libexecdir}/%{name}/geeqie-symlink
%attr(755,root,root) %{_libexecdir}/%{name}/geeqie-tethered-photography
%attr(755,root,root) %{_libexecdir}/%{name}/geeqie-tethered-photography-hook-script
%attr(755,root,root) %{_libexecdir}/%{name}/geocode-parameters.awk
%attr(755,root,root) %{_libexecdir}/%{name}/lensID
%attr(755,root,root) %{_libexecdir}/%{name}/resize-help.sh
%attr(755,root,root) %{_libexecdir}/%{name}/geeqie-exif-datetime-to-file
%{_datadir}/metainfo/org.geeqie.Geeqie.metainfo.xml

%files -n bash-completion-geeqie
%defattr(644,root,root,755)
%{bash_compdir}/geeqie
