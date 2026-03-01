pkgname = "git-pages"
pkgver = "0.10.2"
pkgrel = 0
build_style = "go"
hostmakedepends = ["go"]
makedepends = ["dinit-chimera"]
pkgdesc = "Static site server for use with Git forges"
license = "0BSD"
url = "https://codeberg.org/git-pages/git-pages"
source = f"https://codeberg.org/git-pages/git-pages/archive/v{pkgver}.tar.gz"
sha256 = "d0b7e5c1f1a34bfedcb2c307d0be86ce6fc6a7c69116a591a4558835f4d038de"


def post_install(self):
    self.install_service(self.files_path / "git-pages")
    self.install_sysusers(self.files_path / "sysusers.conf")
    self.install_tmpfiles(self.files_path / "tmpfiles.conf")
