pkgname = "gitte"
pkgver = "0.11.1"
pkgrel = 0
build_style = "meson"
hostmakedepends = [
    "cargo-auditable",
    "desktop-file-utils",
    "gettext",
    "meson",
    "ninja",
    "pkgconf",
]
makedepends = [
    "gtk4-devel",
    "libadwaita-devel",
    "libgit2-devel",
]
pkgdesc = "Gtk4 git client"
license = "AGPL-3.0-or-later"
url = "https://codeberg.org/ckruse/Gitte"
source = f"https://codeberg.org/ckruse/Gitte/archive/{pkgver}.tar.gz"
sha256 = "da2072f7c0626e10573d4cc9c5661b9ef55b0d50283263f90191b15f036908ca"


def post_prepare(self):
    from cbuild.util import cargo

    cargo.Cargo(self, wrksrc=".").vendor()


def post_install(self):
    self.install_license("COPYING")
