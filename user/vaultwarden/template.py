pkgname = "vaultwarden"
pkgver = "1.38.0"
pkgrel = 0
build_style = "cargo"
make_build_args = [
    "--features",
    "postgresql sqlite s3",
]
make_install_args = [*make_build_args]
make_check_args = [*make_build_args]
hostmakedepends = [
    "cargo-auditable",
    "pkgconf",
]
makedepends = [
    "openssl4-devel",
    "postgresql16-client-devel",
    "sqlite-devel",
    "zstd-devel",
]
pkgdesc = "Password manager"
license = "AGPL-3.0-or-later"
url = "https://vaultwarden.com"
source = f"https://github.com/dani-garcia/vaultwarden/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "0a619473e7b66bad9e8c6005a55591a2cd99de21b88fe586b60dd473e46b8c92"


def post_install(self):
    self.install_license("LICENSE.txt")
