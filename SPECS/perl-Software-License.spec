%bcond_with perl_Software_License_enables_extra_test
%bcond_with perl_Software_License_enables_optional_test

Name:           perl-Software-License
Version:        0.104007
Release:        1%{?dist}
Summary:        Templated software licenses
Summary(ru):    Шаблоны распространённых OSS-лицензий

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Software-License
Source0:        https://cpan.metacpan.org/authors/id/L/LE/LEONT/Software-License-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.78

BuildRequires:  perl(Carp)
BuildRequires:  perl(Data::Section)
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(IO::Dir)
BuildRequires:  perl(Module::Load)
BuildRequires:  perl(Test::More) >= 0.88
BuildRequires:  perl(Text::Template)
BuildRequires:  perl(Try::Tiny)
BuildRequires:  perl(parent)
BuildRequires:  perl(strict)
BuildRequires:  perl(utf8)
BuildRequires:  perl(warnings)

%if %{with perl_Software_License_enables_optional_test}
BuildRequires:  perl(CPAN::Meta) >= 2.120900
BuildRequires:  perl(Software::License::CCpack)
%endif

%if %{with perl_Software_License_enables_extra_test}
BuildRequires:  perl(Encode)
BuildRequires:  perl(Test::Pod)
%endif

%description
Software-License contains templates for common open source software licenses.

%description -l ru
Software-License содержит шаблоны наиболее распространённых лицензий свободного
ПО, пригодные для программного формирования текстов LICENSE.

%prep
%setup -q -n Software-License-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%{__rm} -rf %{buildroot}

%make_install

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%make_build test

%if %{with perl_Software_License_enables_extra_test}
# RU: xt обычно содержит «авторские/релизные» тесты и реагирует на переменные окружения.
# EN: xt usually contains author/release tests and reacts to environment variables.
export AUTOMATED_TESTING=1
export EXTENDED_TESTING=1
export RELEASE_TESTING=1
%{make_build} test TEST_FILES="$(find xt -name '*.t' -print | sort | tr '\n' ' ')"
%endif

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.104007-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
