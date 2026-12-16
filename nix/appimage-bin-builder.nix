# SPDX-FileCopyrightText: 2026 Froststrap
#
# SPDX-License-Identifier: MPL-2.0

{
  lib,
  fontconfig,
  appimageTools,
  fetchurl,
  makeDesktopItem,
  version,
  sha256,
}:
let
  src = fetchurl {
    url = "https://github.com/Awakestrap/Awakestrap/releases/download/v${version}/awakestrap-linux-x86_64.AppImage";
    inherit sha256;
  };

  appimageContents = appimageTools.extractType2 {
    inherit version src;
    pname = "awakestrap";
  };

  desktopItem = makeDesktopItem {
    name = "awakestrap";
    desktopName = "Awakestrap";
    comment = "A cross-platform Roblox bootstrapper, focused on performance and customization.";
    exec = "awakestrap %u";
    icon = "awakestrap";
    categories = [ "Game" ];
    mimeTypes = [
      "x-scheme-handler/roblox"
      "x-scheme-handler/roblox-player"
      "x-scheme-handler/roblox-studio"
      "x-scheme-handler/roblox-studio-auth"
    ];
  };
in
appimageTools.wrapType2 {
  pname = "awakestrap";
  inherit version src;

  extraPkgs =
    pkgs: with pkgs; [
      icu
      fontconfig
      dbus
    ];

  # list values must end with ";". makeDesktopItem omits it.
  extraInstallCommands = ''
    install -Dm644 ${desktopItem}/share/applications/awakestrap.desktop \
        $out/share/applications/awakestrap.desktop

    sed -i -E '/^(Categories|MimeType)=/ s/([^;])$/\1;/' \
        $out/share/applications/awakestrap.desktop

    install -Dm644 ${appimageContents}/usr/share/icons/hicolor/scalable/apps/Awakestrap.png \
        $out/share/icons/hicolor/512x512/apps/awakestrap.png
  '';

  meta = {
    description = "A cross-platform Roblox bootstrapper, focused on performance and customization.";
    homepage = "https://github.com/Awakestrap/Awakestrap";
    license = lib.licenses.mpl20;
    platforms = [ "x86_64-linux" ];
  };
}
