pkgname = "mautrix-discord"
pkgver = "0.7.7"
pkgrel = 1
_gitrev = "49b87fa6389ba8443e209f24abc7ab3a79b0e962"
build_style = "go"
make_build_args = [
    f"-ldflags=-X main.Tag=v{pkgver} -X main.Commit={_gitrev}",
]
hostmakedepends = ["go"]
makedepends = ["dinit-chimera", "libolm-devel"]
pkgdesc = "Matrix bridge for discord"
license = "AGPL-3.0-or-later"
url = "https://go.mau.fi/mautrix-discord"
source = f"https://github.com/mautrix/discord/archive/{_gitrev}.tar.gz"
sha256 = "ee6f82091d0006f0d4e3079f71a9411b9103af7301e12c0386a8bfb8b512853e"


def post_install(self):
    self.install_service(self.files_path / "mautrix-discord")
    self.install_tmpfiles(self.files_path / "tmpfiles.conf")
    self.install_sysusers(self.files_path / "sysusers.conf")
    self.install_license("LICENSE")
