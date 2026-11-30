# LocalExile Mercenary Warrant

Mercenary Warrants built to order for [LocalExile](https://github.com/LocalExile/LocalExile), the local server for the
Path of Exile 3.29.3c client: pick a build, a level, a name and the skills with their supports, and the warrant that
lands in the bag carries exactly that loadout. Put it in the map device, open a map, and the mercenary comes out
fighting the way you built it.

Submitted upstream as [LocalExile-Mods #96](https://github.com/LocalExile/LocalExile-Mods/pull/96); this repository is
where it is developed and tested.

## What it does

`/warrant <build> <level> <first> <second> <flavour> [skill[:support,support]]...` puts the warrant in the bag.
`/warrant list build|skill|support|name` shows the rows to pick from.

The page at `http://127.0.0.1:6120/` lays the same command out with dropdowns, a search box for the builds and one for
the skills (English, Chinese, or the row number), **Fill from build** to roll the build's own skills the way the game
does, and 中 / EN. See [mod/warrant/README.md](mod/warrant/README.md) for the command and settings reference.

## Install

One of these:

- **Waypoint** — Browse panel, from this repository's `mods.json` (see below).
- **From a release** — download [warrant-1.0.0.zip](https://github.com/jienile297-lang/LocalExile-warrant/releases/download/warrant-v1.0.0/warrant-1.0.0.zip)
  and extract it into `Mods/Binaries/warrant/`: `warrant.dll` beside `mod.json`, `settings.json` and `panel.html`.
- **From source** — copy `mod/warrant/` into `Mods/Binaries/warrant/`; the Gateway compiles the `.cs` beside `mod.json`
  when it loads the folder, so no project build is needed.

Then `/mod` in game lists it. It works with LocalExile **v0.7.1-beta**, the release whose Mercenaries tables and
`MercenaryContract` item field it reads.

## Building the project

The mod also builds as a normal C# project against a LocalExile checkout:

```
dotnet build mod/warrant/warrant.csproj -c Release -p:LocalExileRoot=D:\LocalExile-src
```

`-p:LocalExileRoot` is the checkout to compile against (`GameServer.Modding`, `GameServer.Gateway`,
`GameServer.Core` and the `Game` module); it builds into that checkout's `Mods/Binaries/warrant/` as `warrant.dll`.
Without it the mod is a script mod: the loose `.cs` in the folder is enough, which is how the copy above runs.

## Testing

Tested against LocalExile v0.7.1-beta with the real client: warrants built from chat and from the page arrive in the
bag with the supports picked. A mercenary hired from one has **not** been checked in game yet (a warrant only summons
in a map).

## License

Apache 2.0, the same as [LocalExile-Mods](https://github.com/LocalExile/LocalExile-Mods); see [LICENSE](LICENSE).
