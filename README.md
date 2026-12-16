<h1 align="center">
    Awakestrap
</h1>

<p align="center">
    Awakestrap is a community fork of <a href="https://github.com/Froststrap/Froststrap"><strong>Froststrap</strong></a>,
    a cross-platform Roblox bootstrapper focused on performance and customization.
    Froststrap itself builds on <a href="https://github.com/fishstrap/fishstrap"><strong>Fishstrap</strong></a>
    and <a href="https://github.com/bloxstraplabs/bloxstrap"><strong>Bloxstrap</strong></a>.
</p>

<p align="center">
    <picture>
        <source media="(prefers-color-scheme: dark)" srcset="./.resources/awakestrap-full-dark.webp" />
        <source media="(prefers-color-scheme: light)" srcset="./.resources/awakestrap-full-light.webp" />
        <img src="./.resources/awakestrap-full-light.webp" alt="Awakestrap — a Froststrap fork" />
    </picture>
</p>

> [!IMPORTANT]
> This is a **fresh fork**. The source tree has been rebranded, but Awakestrap does not
> have published installers, an update feed, a website, a Discord server, or a winget/AUR
> package yet. The download table below is a placeholder until releases are set up.

## Status

- Rebranded from Froststrap `2.0.12` (upstream `main` as of 2026-12-16).
- Namespaces, assemblies, project names, app-data paths, registry keys, bundle IDs,
  packaging, workflows, icons, and user-facing strings now use **Awakestrap**.
- The first Awakestrap version is `1.0.0` so it does not collide with Froststrap releases.
- Upstream copyright notices and license headers are preserved. See [Credits](#credits--license).

## Building from source

Prerequisites:

- .NET SDK 11
- Rust (2024 edition toolchain, `nightly` is used for release builds)
- The git submodules (FluentAvalonia, Velopack, virtualdisplay, mod-generator)
- On Windows: Visual Studio 2022 Build Tools with the "Desktop development with C++"
  workload and a Windows 11 SDK (needed to link the Rust backend)

```bash
git clone --recurse-submodules https://github.com/Awakestrap/Awakestrap.git
cd Awakestrap
dotnet build Awakestrap.slnx
```

Release builds and installers are produced through the `xtask` crate:

```bash
cd build
cargo xtask restore
cargo xtask build
cargo xtask --configuration release publish
```

On Linux, the flake at the repository root provides a development shell: `nix develop`.
The upstream build guide at <https://docs.froststrap.xyz/docs/contributing/build-from-source>
still documents the dependency list and output layout.

The application icon, wordmark banners, and installer artwork are generated from
`scripts/generate-brand-assets.py` (requires Pillow). Run it if you change the branding:

```bash
python -m pip install pillow
python scripts/generate-brand-assets.py
```

## Download (not published yet)

| System | Planned package |
| :- | :- |
| Windows | `awakestrap-windows-x86_64.msi` |
| macOS (Apple Silicon) | `awakestrap-macos-aarch64-Setup.pkg` |
| macOS (Intel) | `awakestrap-macos-x86_64-Setup.pkg` |
| Debian/Ubuntu | `awakestrap-linux-x86_64.deb` |
| Fedora/RHEL | `awakestrap-linux-x86_64.rpm` |
| Universal Linux | `awakestrap-linux-x86_64.AppImage` |
| Nix | `nix run github:Awakestrap/Awakestrap` (after the repo is published) |

Once a release is tagged, the CI workflows in `.github/workflows/` publish the same artifact
set as upstream. The update feed URL is `https://github.com/Awakestrap/packages`; create
that repository (or change `UpdateRepository` in `Awakestrap/UpdaterManager.cs`) before
enabling automatic updates.

## Features

Awakestrap carries over Froststrap's feature set, including:

- Customizable bootstrapper, themes, fonts, backgrounds, and window backdrops
- Mod support (multi-mod, community mods, custom cursors, fonts, and sounds)
- FastFlag profiles, allowlist helpers, and a FastFlag editor
- Account manager, region selector, server browser, and quick play
- Discord Rich Presence for Player and Studio, plus Studio plugin integration
- Playtime tracking, server history, and automatic rejoin
- Roblox channel switching, update blocking, and fixed install folders

More features are inherited from upstream over time. Please report Awakestrap-specific
bugs here, not on Froststrap's issue tracker.

## Upstream services used by this fork

A few pieces intentionally still point at upstream infrastructure because they are signed,
hosted, or maintained by Froststrap. Replace them if you run your own infrastructure:

| Component | Current source | Where to change |
| :- | :- | :- |
| Remote config (`Data.json`, P-256 signed) | `Froststrap/config` | `Awakestrap.Core/ProjectInfo.cs` and `Awakestrap/RemoteData.cs` |
| Studio RPC plugin | `Froststrap/FroststrapStudioRPC` | `Awakestrap/StudioPluginManager.cs` |
| Discord Rich Presence applications | Froststrap/Bloxstrap app IDs | `Awakestrap/Integrations/*RichPresence.cs` |
| FluentAvalonia / Velopack / native backend submodules | Froststrap forks | `.gitmodules` |
| `Froststrap.DiscordRPC` and `Froststrap.LucideAvalonia` NuGet packages | nuget.org | `Awakestrap/Awakestrap.csproj` |

Internally, the app uses its own data locations (`%APPDATA%\Awakestrap`,
`%LOCALAPPDATA%\Awakestrap`, `~/Library/Application Support/Awakestrap`, XDG paths),
registry key `Software\Awakestrap`, bundle ID `xyz.awakestrap.desktop`, and executable
name `awakestrap`, so it can be installed side by side with Froststrap.

## Credits & license

Awakestrap is licensed under the [Mozilla Public License 2.0](./LICENSE), the same license
as Froststrap. Original Froststrap copyright notices are retained in the source files and
are listed in [NOTICE.md](./NOTICE.md).

This project is not affiliated with, endorsed by, or sponsored by Froststrap, Fishstrap,
Bloxstrap, or Roblox Corporation. Roblox is a trademark of Roblox Corporation.
