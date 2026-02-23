pkgname = "mautrix-discord"
pkgver = "0.7.8"
pkgrel = 0
_gitrev = "c27e0d36dbcc09c23ef3c753587ef1c9b9e226c3"
build_style = "go"
make_build_args = [
    f"-ldflags=-X main.Tag=v{pkgver} -X main.Commit={_gitrev}",
]
hostmakedepends = ["go"]
makedepends = ["dinit-chimera", "libolm-devel"]
pkgdesc = "Matrix bridge for discord"
license = "AGPL-3.0-or-later"
url = "https://go.mau.fi/mautrix-discord"
source = (
    f"https://github.com/mautrix/discord/archive/refs/tags/v{pkgver}.tar.gz"
)
sha256 = "5430fb23fe88aa1bdc1298a2928271d7b511762523252f7e6cb9942a8cfcc77c"


def post_install(self):
    self.install_service(self.files_path / "mautrix-discord")
    self.install_tmpfiles(self.files_path / "tmpfiles.conf")
    self.install_sysusers(self.files_path / "sysusers.conf")
    self.install_license("LICENSE")
