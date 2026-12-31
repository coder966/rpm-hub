Name:          visualvm
Version:       2.2.2
Release:       1%{?dist}
Summary:       Visual VM
License:       GPL-2.0
URL:           https://visualvm.github.io/
Packager:      Khalid Alharisi <coder966@gmail.com>

%define version_no_dots %(echo %{version} | tr -d '.')
Source0:       https://github.com/oracle/visualvm/releases/download/%{version}/visualvm_%{version_no_dots}.zip
Source1:       visualvm.desktop
Source2:       https://raw.githubusercontent.com/oracle/visualvm/master/integrations/vscode/images/extension_icon.png


BuildRequires: desktop-file-utils
AutoReqProv: no

%define __brp_check_rpaths %{nil}
%define debug_package %{nil}
%global __strip /bin/true
%global __jar_repack %{nil}



%description
VisualVM is a visual tool integrating commandline JDK tools and lightweight profiling capabilities.
Designed for both development and production time use.



%prep
unzip -q %{SOURCE0}


%setup -q -T -D -n visualvm_%{version_no_dots}


%build



%install


mkdir -p %{buildroot}/opt/%{name}
cp -a * %{buildroot}/opt/%{name}

install -pDm644 %{SOURCE2} %{buildroot}%{_datadir}/pixmaps/%{name}.png
install -pDm644 %{SOURCE2} %{buildroot}/opt/%{name}/icon.png

cp %{SOURCE1} %{name}.desktop
sed -i 's/@VERSION@/%{version}/g' %{name}.desktop
desktop-file-install --dir=%{buildroot}%{_datadir}/applications %{name}.desktop



%files
/opt/%{name}
%{_datadir}/pixmaps/%{name}.png
%{_datadir}/applications/%{name}.desktop



%changelog
* Thu Dec 31 2026 RPM Bot <rpm-bot@coder966.net> - 2.2.2
- Update to 2.2.2

* Wed Dec 30 2026 RPM Bot <rpm-bot@coder966.net> - null
- Update to null

* Wed Dec 16 2026 RPM Bot <rpm-bot@coder966.net> - 2.2.2
- Update to 2.2.2

* Wed Dec 16 2026 RPM Bot <rpm-bot@coder966.net> - null
- Update to null

* Wed Sep 09 2026 RPM Bot <rpm-bot@coder966.net> - 2.2.2
- Update to 2.2.2

* Sat Jun 13 2026 RPM Bot <rpm-bot@coder966.net> - 2.2.1
- Update to 2.2.1

* Fri Jun 12 2026 RPM Bot <rpm-bot@coder966.net> - null
- Update to null

* Fri May 15 2026 RPM Bot <rpm-bot@coder966.net> - 2.2.1
- Update to 2.2.1
