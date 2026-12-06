# Empacotamento Fedora/COPR do driver ESC/P-R da Epson.
# Fonte: espelho do código publicado pela Epson em
#   https://github.com/mwprado/epson-inkjet-printer-escpr  (branch main)
# Este spec vive no branch "fedora" do mesmo repositório.

# Commit do branch main com o fonte desta versão (não depende de tag).
%global commit 962acc2fb67d0d1b8317b9205bbffb2f5ca8f9c4
%global shortcommit %(echo %{commit} | cut -c1-7)
%global forgeurl https://github.com/mwprado/epson-inkjet-printer-escpr
%{!?_cups_serverbin: %global _cups_serverbin %{_prefix}/lib/cups}
%{!?ldconfig_scriptlets: %global ldconfig_scriptlets %{nil}}

Name:           epson-inkjet-printer-escpr
Version:        1.8.10
Release:        3%{?dist}
Summary:        Epson Inkjet Printer Driver (ESC/P-R) for CUPS

License:        GPL-2.0-or-later
URL:            https://download-center.epson.com/
Source0:        %{forgeurl}/archive/%{commit}/%{name}-%{shortcommit}.tar.gz
# GCC 14+ (Fedora) trata declaração implícita de função como erro.
Patch0:         0001-Fix-implicit-function-declarations.patch

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  cups-devel

Requires:       cups-filters
# Mesmo nome do pacote antigo do Fedora (1.7.21, aposentado depois do F41) e do RPM
# oficial da Epson (que instala em /opt): a versão maior faz o dnf substituí-los.

%description
Filter program used with CUPS that provides high-quality printing on
Seiko Epson color inkjet printers that understand the ESC/P-R language.

The list of supported models is on the Epson Download Center
(search for the printer and choose Linux).

%prep
%autosetup -p1 -n %{name}-%{commit}
# Os PPDs são instalados à mão em %%install: tira o diretório ppd/ do automake
# (assim o build não depende de ppd/Makefile.am, que falta em alguns tarballs).
sed -i '/^[[:space:]]*ppd[[:space:]]*\\$/d; /^[[:space:]]*ppd\/Makefile[[:space:]]*\\$/d' Makefile.am configure.ac

%build
# O tarball traz um configure velho; regenerar evita problemas com autotools novos.
autoreconf -fi
%configure \
    --disable-static \
    --disable-lsb \
    --with-cupsfilterdir=%{_cups_serverbin}/filter \
    --with-cupsppddir=%{_datadir}/ppd
# Sem RPATH /usr/lib64 no filtro (o check-rpaths do Fedora recusa).
sed -i -e 's|^hardcode_libdir_flag_spec=.*|hardcode_libdir_flag_spec=""|' \
       -e 's|^runpath_var=LD_RUN_PATH|runpath_var=DIE_RPATH_DIE|' libtool
%make_build

%install
%make_install
# libescpr é privada do filtro: sem .la e sem o link .so de desenvolvimento.
find %{buildroot} -name '*.la' -delete
rm -f %{buildroot}%{_libdir}/libescpr.so
# PPDs comprimidos, como o resto do Fedora.
install -d %{buildroot}%{_datadir}/ppd/%{name}
install -pm0644 ppd/*.ppd %{buildroot}%{_datadir}/ppd/%{name}/
gzip -n9 %{buildroot}%{_datadir}/ppd/%{name}/*.ppd

%ldconfig_scriptlets

%post
# Avisa o CUPS que há PPDs novos (não falha se o CUPS estiver parado).
/usr/bin/systemctl try-restart cups.service >/dev/null 2>&1 || :

%files
%license COPYING
%doc AUTHORS NEWS README
%{_cups_serverbin}/filter/epson-escpr
%{_cups_serverbin}/filter/epson-escpr-wrapper
%{_libdir}/libescpr.so.1*
%{_datadir}/ppd/epson-inkjet-printer-escpr/

%changelog
* Sun Dec 06 2026 Moacyr Waldemiro Prado Neto <mwprado@users.noreply.github.com> - 1.8.10-3
- Remove o RPATH /usr/lib64 do filtro epson-escpr

* Sun Dec 06 2026 Moacyr Waldemiro Prado Neto <mwprado@users.noreply.github.com> - 1.8.10-2
- Patch para declarações implícitas de função (build falhava com GCC 14+ no Fedora)

* Sun Dec 06 2026 Moacyr Waldemiro Prado Neto <mwprado@users.noreply.github.com> - 1.8.10-1
- Empacotamento para Fedora 44+/rawhide no COPR, a partir do fonte GPL da Epson
- Filtro em %%{_cups_serverbin}/filter e PPDs em %%{_datadir}/ppd (fora de /opt)
