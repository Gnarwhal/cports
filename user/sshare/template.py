pkgname = "sshare"
pkgver = "2.0.0"
pkgrel = 0
build_style = "python_pep517"
make_build_env = {
    "SETUPTOOLS_SCM_PRETEND_VERSION": pkgver,
}
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-setuptools_scm",
    "python-wheel",
]
pkgdesc = "Upload files to a server via ssh"
license = "GPL-3.0-or-later"
url = "https://forge.monodon.me/Gnarwhal/sshare"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "668cfa61595faa5124e3f2c8c7b07a45c8e33a1a7c37c1cef66d7d03beda7e39"
# no tests
options = ["!check"]
