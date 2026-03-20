%define	pkgname	forwardable
Summary:	Provides delegation of specified methods to a designated object
Name:		ruby-forwardable
Version:	1.3.3
Release:	2
License:	Ruby or BSD-2-Clause
Group:		Development/Languages
Source0:	https://rubygems.org/downloads/%{pkgname}-%{version}.gem
# Source0-md5:	1c545aebc853bf352f43e6801ed1c1f4
URL:		https://github.com/ruby/forwardable
BuildRequires:	rpm-rubyprov
BuildRequires:	rpmbuild(macros) >= 1.665
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Provides delegation of specified methods to a designated object.

%prep
%setup -q -n %{pkgname}-%{version}

%build
%__gem_helper spec

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{ruby_vendorlibdir},%{ruby_specdir}}
cp -a lib/* $RPM_BUILD_ROOT%{ruby_vendorlibdir}
cp -p %{pkgname}-%{version}.gemspec $RPM_BUILD_ROOT%{ruby_specdir}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%{ruby_vendorlibdir}/forwardable.rb
%{ruby_vendorlibdir}/forwardable
%{ruby_specdir}/%{pkgname}-%{version}.gemspec
