Name:           nfsqa-ltp
Version:        1.0.0
Release:        1%{?dist}
Summary:        Linux Test Project NFS test subset
License:        GPL-2.0-only
URL:            https://github.com/linux-test-project/ltp
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  automake
BuildRequires:  autoconf
BuildRequires:  glibc-devel
BuildRequires:  libacl-devel
BuildRequires:  libcap-devel
BuildRequires:  libaio-devel
BuildRequires:  pkg-config
BuildRequires:  m4
BuildRequires:  git

Requires:       nfs-utils

%description
NFS-specific tests from the Linux Test Project: byte-range lock
testing (multi-process and multi-client), fsx random I/O torture
test, and NFS stress tests.

%prep
%setup -q

%build
autoreconf -fi || true
./configure --prefix=/opt/nfsqa/ltp
make -C testcases/network/nfs/fsx-linux || true
make -C testcases/network/nfsv4/locks || true
make -C testcases/network/nfs/nfs_stress || true
make -C testcases/network/nfs/nfslock01 || true
make -C testcases/network/nfs/nfsstat01 || true

%install
mkdir -p %{buildroot}/opt/nfsqa/ltp
cp -a testcases/network/nfsv4/locks %{buildroot}/opt/nfsqa/ltp/ 2>/dev/null || true
cp -a testcases/network/nfs/fsx-linux %{buildroot}/opt/nfsqa/ltp/ 2>/dev/null || true
cp -a testcases/network/nfs/nfs_stress %{buildroot}/opt/nfsqa/ltp/ 2>/dev/null || true
cp -a testcases/network/nfs/nfslock01 %{buildroot}/opt/nfsqa/ltp/ 2>/dev/null || true
mkdir -p %{buildroot}%{_bindir}
install -m 755 bin/nfsqa-ltp-locktests %{buildroot}%{_bindir}/
install -m 755 bin/nfsqa-ltp-fsx %{buildroot}%{_bindir}/

%files
/opt/nfsqa/ltp/
%{_bindir}/nfsqa-ltp-locktests
%{_bindir}/nfsqa-ltp-fsx

%changelog
* Sat Apr 05 2026 NextNFS QA <nfsqa@localhost> - 1.0.0-1
- Initial RPM packaging of LTP NFS tests
