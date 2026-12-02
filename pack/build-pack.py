"""Build TC's Lights Out, a horror pack on top of Fabulously Optimized.

The build starts from the Fabulously Optimized .mrpack, adds the mods in
MODS with their required libraries and the configs in config/.

Usage:
  python3 build-pack.py mrpack   writes dist/lightsout.tismcraft.<release>.mrpack
  python3 build-pack.py server   writes dist/lightsout.server.json

tools/install-mrpack-server.py reads server.json and installs the server
mods.
"""
import json
import pathlib
import re
import sys
import urllib.parse
import zipfile
import io

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
import packbuild  # noqa: E402
import quests  # noqa: E402

# Change RELEASE for each change to the pack that players must download.
# Add 0.1 for new content, and 1 for a new world or a large change.
RELEASE = "1.4"

GAME_VERSION = "1.21.1"
# Some mods need Fabric Loader 0.20.1 or later. Fabulously Optimized 6.5.0
# sets 0.19.3.
FABRIC_LOADER = "0.20.1"
SOURCE = ("https://cdn.modrinth.com/data/1KVo5zza/versions/N276l2ON/"
          "Fabulously.Optimized-v6.5.0.mrpack")

# Modrinth projects. The build takes the newest Fabric version for
# GAME_VERSION and adds its required libraries.
MODS = [
    # 1. The horror
    # Five stalkers. From The Fog is Herobrine. Kenny is a curse that only
    # the death of the Ender Dragon stops. Hollow Steve is a boss that you
    # must defeat ten times. Corner Entity watches from dark corners and
    # freezes when you look at it. Face of Horror puts faces in dark corners
    # and whispers near the player.
    # Simple Mimics is not in the pack: version 1.5.0 crashes the server
    # (a NullPointerException in its chat code after it spawns a mimic) and
    # keeps the server process alive after `stop`.
    # Cosmic Horror is not in the pack: it sends the IP address of the
    # player to ip-api.com and opens the camera app on Windows.
    "from-the-fog", "kenny", "hollowsteve", "corner-entity", "face-of-horror",
    # The mind: a sanity meter, and a penalty for a long time in the dark.
    "sanity-renewed", "murk",
    # Sanity Renewed needs these, but Modrinth does not list them.
    "architectury-api", "forge-config-api-port",
    # The night: a short day and a long night, real darkness, and moon
    # events. ServerCore keeps the number of monsters low (see config/).
    # Preferred Gamerules sets the gamerules of a new world.
    "betterdays", "true-darkness-refabricated", "enhanced-celestials",
    "preferred-gamerules",
    # Sound: tense ambience and echo in caves.
    "tense-ambience", "sound-physics-remastered",
    # Footsteps for players and mobs, so that you hear things walk near you.
    "presence-footsteps",
    # Sound for each biome, cave and time of day.
    "ambientsounds",
    # A resource pack with more real sounds for the vanilla blocks and mobs.
    "enhanced-audio",
    # Dust in the air of caves.
    "cave-dust",
    # Fake players join, fake chat, lightning near you and strange signs.
    # Only on the server.
    "server-side-horror",
    # 2. The world
    "tectonic", "terralith", "incendium", "nullscape",
    "yungs-better-dungeons", "yungs-better-mineshafts", "yungs-better-strongholds",
    "yungs-better-desert-temples", "yungs-better-ocean-monuments",
    "yungs-better-nether-fortresses", "yungs-better-witch-huts", "yungs-bridges",
    "yungs-extras", "dungeons-and-taverns", "structory",
    "deeperdarker",  # the Otherside, a dark dimension below the ancient city
    # 3. Survival
    "odyssey-quests",  # quests: the questline is in quests.py
    "farmers-delight-refabricated", "travelersbackpack", "toms-storage",
    "lootr", "shared-lootr", "universal-graves", "just-player-heads",
    # The pack has no map, no vein mining, no tree felling and no food
    # numbers on the screen. These break the immersion of a horror pack.
    "emi", "mouse-tweaks",
    # Hollow Steve needs Fabric API 0.116.17 or later. Fabulously Optimized
    # 6.5.0 has 0.116.12, so the build takes the newest one (see FO_REMOVE).
    "fabric-api",
    # Proximity voice, and radios and walkie-talkies for a long distance.
    "simple-voice-chat", "simple-radio",
    # The game turns off chat for some accounts, for example accounts in the
    # UK without age verification. This client mod turns chat on again.
    "no-chat-restrictions",
    "smuc",  # update checker: see VERSION_URL
    "hailwall",  # kicks a client with another release: see release_marker()
    # 4. Optimization (Fabulously Optimized has the client side)
    "servercore", "chunky", "noisium", "vmp-fabric", "scalablelux",
    "alternate-current",
    # One shader, made for horror: Hysteria, the successor of Insanity. It is
    # off by default. Complementary Reimagined was too bright and vivid.
    "hysteria-shaders",
]

FOLDERS = {"mod": "mods", "shader": "shaderpacks", "resourcepack": "resourcepacks"}

# Fabulously Optimized is a client pack. Its files allow the server side,
# but most of them are for the client only. Only these FO files go on the
# server (file name prefixes).
FO_SERVER = ["fabric-api-", "fabric-language-kotlin-", "lithium-fabric-",
             "modernfix-fabric-", "ferritecore-", "cloth-config-",
             "yet_another_config_lib_v3-", "NoChatReports-"]

# Fabulously Optimized files that are not in the pack (file name prefixes).
# MODS has a newer Fabric API.
FO_REMOVE = ["fabric-api-"]

# Lines in the options.txt of Fabulously Optimized. The game reads this
# file only on the first start. The build replaces a line with the same
# key, or adds the line. Tom's Storage and Travelers Backpack both use B,
# so the storage terminal moves to K. Fabulously Optimized unbinds the Iris
# key on K. Simple Radio and Travelers Backpack both use Z, so the radio
# moves to R. Fabulously Optimized unbinds the Iris key on R.
OPTIONS = {"key_key.toms_storage.open_terminal": "key.keyboard.k",
           "key_key.simpleradio.use_handheld": "key.keyboard.r"}

# Exact versions for some projects (slug: version number), instead of the
# newest one. Moonlight 1.21.1-3.9.0 (2026-11-30) has a mixin into a client
# screen, and the dedicated server does not start with it.
# Deeper and Darker 2.0.0s-beta.2 (2026-11-26) logs "has no attributes"
# for each of its mobs. 1.3.3-plus-b is the last release.
PINNED = {"moonlight": "1.21.1-3.8.5", "deeperdarker": "1.3.3-plus-b-fabric+1.21"}

# Mods that do not go on the server (file name prefixes). CreativeCore is
# a library of AmbientSounds, which is a client mod.
SERVER_EXCLUDE = ["CreativeCore_"]

# Mods that must be on both sides, whatever Modrinth says.
SERVER_TOO = []

# Simple Modpack Update Checker reads `version = "..."` from this file. If
# it is not the RELEASE of the pack, the title screen tells the player to
# update. Change version.toml in the same commit as RELEASE.
VERSION_FILE = HERE.parent / "version.toml"
VERSION_URL = ("https://raw.githubusercontent.com/ThePaperTrailTeam/"
               "TismCraftLightsOut/main/version.toml")

RELEASES_URL = "https://github.com/ThePaperTrailTeam/TismCraftLightsOut/releases"
UPDATE_MESSAGE = (f"Your TC's Lights Out pack does not match the server. The server runs "
                  f"release {RELEASE}. Download it from {RELEASES_URL}")

NAME = "TC's Lights Out"
SUMMARY = ("A survival horror pack: a long night, few monsters, five stalkers "
           "and a sanity meter.")

API = "https://api.modrinth.com/v2"


def api(path, **query):
    url = f"{API}/{path}"
    if query:
        url += "?" + urllib.parse.urlencode(query)
    return json.loads(packbuild.get(url))


def newest_version(project, slug, project_type="mod"):
    query = {"game_versions": json.dumps([GAME_VERSION])}
    if project_type == "mod":
        query["loaders"] = '["fabric"]'
    versions = api(f"project/{project}/version", **query)
    if not versions:
        sys.exit(f"{project} has no Fabric version for {GAME_VERSION}")
    if slug in PINNED:
        for version in versions:
            if version["version_number"] == PINNED[slug]:
                return version
        sys.exit(f"{slug} {PINNED[slug]} is not on Modrinth")
    return versions[0]


def project_id(url):
    """Return the Modrinth project ID in a cdn.modrinth.com URL, or None."""
    match = re.match(r"https://cdn\.modrinth\.com/data/([A-Za-z0-9]+)/", url)
    return match.group(1) if match else None


def env_of(project):
    side = {"required": "required", "optional": "optional", "unsupported": "unsupported"}
    return {"client": side.get(project["client_side"], "required"),
            "server": side.get(project["server_side"], "required")}


def add_mods(index):
    """Add MODS and their required libraries. Return the names added."""
    present = {project_id(u) for f in index["files"] for u in f["downloads"]}
    queue = list(MODS)
    added = []
    while queue:
        name = queue.pop(0)
        project = api(f"project/{name}")
        if project["id"] in present:
            continue
        version = newest_version(project["id"], project["slug"], project["project_type"])
        f = [x for x in version["files"] if x["primary"]] or version["files"]
        f = f[0]
        index["files"].append({
            "path": f"{FOLDERS[project['project_type']]}/{f['filename']}",
            "hashes": {"sha1": f["hashes"]["sha1"], "sha512": f["hashes"]["sha512"]},
            "env": ({"client": "required", "server": "unsupported"}
                    if project["project_type"] != "mod"
                    else env_of(project) if name in MODS
                    else {"client": "required", "server": "required"}),
            "downloads": [f["url"]],
            "fileSize": f["size"],
        })
        present.add(project["id"])
        added.append(f"{project['slug']} {version['version_number']}")
        for dep in version["dependencies"]:
            if dep["dependency_type"] == "required" and dep["project_id"] not in present:
                queue.append(dep["project_id"])
    return added


def release_marker():
    """Return (mod ID, jar bytes) of an empty mod that names the release.

    HailWall checks only mod IDs, so the ID holds the release. The server
    requires this ID and kicks a client of another release."""
    mod_id = "tclightsout_" + RELEASE.replace(".", "_")
    meta = {"schemaVersion": 1, "id": mod_id, "version": RELEASE,
            "name": f"{NAME} {RELEASE}", "environment": "client",
            "description": "Marks the release of the pack for the server check."}
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w", zipfile.ZIP_DEFLATED) as jar:
        jar.writestr("fabric.mod.json", json.dumps(meta, indent=2))
    return mod_id, data.getvalue()


def hailwall_config(mod_id):
    """The HailWall config: block the usual cheat mods, require the marker."""
    return json.dumps({
        "mode": "blacklist", "enforce": True, "operatorsBypass": False,
        "requireCompanionMod": True, "verifySignature": True,
        "logModLists": True, "enableAccessLog": True, "accessLogRetentionDays": 5,
        "whitelist": [],
        "blacklist": ["meteor-client", "wurst", "baritone", "xray", "xrayultimate", "freecam"],
        "requiredMods": [mod_id],
        "messageMissingRequired": UPDATE_MESSAGE + ". Missing:",
        "messageNoCompanion": UPDATE_MESSAGE + ".",
    }, indent=2).encode()


def overrides():
    """Return {path in the mrpack: bytes} for the files of the pack."""
    replaced = {}
    configs = HERE / "config"
    for p in (sorted(configs.rglob("*")) if configs.is_dir() else []):
        if p.is_file():
            replaced[f"overrides/config/{p.relative_to(configs).as_posix()}"] = p.read_bytes()
    return replaced


def edit_options(text):
    """Apply OPTIONS to the text of options.txt."""
    lines = text.splitlines()
    for key, value in OPTIONS.items():
        found = [i for i, x in enumerate(lines) if x.split(":", 1)[0] == key]
        if len(found) > 1:
            sys.exit(f"options.txt has {len(found)} lines with the key {key}")
        if found:
            lines[found[0]] = f"{key}:{value}"
        else:
            lines.append(f"{key}:{value}")
    return "\n".join(lines) + "\n"


def enable_resource_packs(text, paths):
    """Add the resource packs in `paths` to the resourcePacks line of
    options.txt. The last pack in the list has the highest priority."""
    lines = text.splitlines()
    found = [i for i, x in enumerate(lines) if x.split(":", 1)[0] == "resourcePacks"]
    if len(found) != 1:
        sys.exit(f"options.txt has {len(found)} resourcePacks lines")
    packs = json.loads(lines[found[0]].split(":", 1)[1])
    for path in paths:
        name = "file/" + path.split("/", 1)[1]
        if name not in packs:
            packs.append(name)
    lines[found[0]] = "resourcePacks:" + json.dumps(packs, separators=(",", ":"))
    return "\n".join(lines) + "\n"


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("mrpack", "server"):
        sys.exit("Usage: python3 build-pack.py <mrpack | server>")
    original = zipfile.ZipFile(io.BytesIO(packbuild.get(SOURCE)))
    index = json.loads(original.read("modrinth.index.json"))
    index["files"] = [f for f in index["files"]
                      if not any(f["path"].startswith("mods/" + p) for p in FO_REMOVE)]
    fo_files = {f["path"] for f in index["files"]}
    added = add_mods(index)
    index["dependencies"]["fabric-loader"] = FABRIC_LOADER
    for f in index["files"]:
        if any(f["path"].startswith("mods/" + p) for p in SERVER_TOO):
            f["env"] = {"client": "required", "server": "required"}
    packbuild.DIST.mkdir(exist_ok=True)

    if sys.argv[1] == "server":
        files = [{"path": f["path"], "sha512": f["hashes"]["sha512"], "url": f["downloads"][0]}
                 for f in index["files"]
                 if f["path"].startswith("mods/")
                 and f.get("env", {}).get("server", "required") != "unsupported"
                 and not any(f["path"].startswith("mods/" + p) for p in SERVER_EXCLUDE)
                 and (f["path"] not in fo_files
                      or any(f["path"].startswith("mods/" + p) for p in FO_SERVER))]
        output = packbuild.DIST / "lightsout.server.json"
        output.write_text(json.dumps({"dependencies": index["dependencies"],
                                      "files": files,
                                      "overrides": ["overrides/config/"]}, indent=2))
        print(f"{output}: {len(files)} server mods")
        return

    version = f"lightsout.tismcraft.{RELEASE}"
    index.update(versionId=version, name=NAME, summary=SUMMARY)
    replaced = overrides()
    options = "overrides/config/yosbr/options.txt"
    packs = [f["path"] for f in index["files"]
             if f["path"].startswith("resourcepacks/") and f["path"] not in fo_files]
    replaced[options] = enable_resource_packs(
        edit_options(original.read(options).decode()), packs).encode()
    for path, data in quests.quest_files().items():
        replaced[f"overrides/config/heracles/{path}"] = data
    latest = VERSION_FILE.read_text().strip()
    if latest != f'version = "{RELEASE}"':
        sys.exit(f"{VERSION_FILE.name} says {latest!r}, but RELEASE is {RELEASE}")
    replaced["overrides/config/simple-modpack-update-checker.json"] = json.dumps(
        {"configVersion": 2, "localVersion": RELEASE, "identifier": VERSION_URL},
        indent=2).encode()
    mod_id, marker = release_marker()
    replaced[f"overrides/mods/{mod_id}.jar"] = marker
    replaced["overrides/config/hailwall.json"] = hailwall_config(mod_id)
    # The Modrinth App and Prism Launcher use overrides/icon.png as the
    # instance icon.
    replaced["overrides/icon.png"] = (HERE / "pack-icon.png").read_bytes()
    output = packbuild.DIST / f"{version}.mrpack"
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as zipped:
        zipped.writestr("modrinth.index.json", json.dumps(index, indent=2))
        for item in original.infolist():
            if item.filename.startswith("overrides/") and item.filename not in replaced:
                zipped.writestr(item, original.read(item))
        for path, data in replaced.items():
            zipped.writestr(path, data)
    print(f"{output}: {len(index['files'])} files, {len(added)} added:")
    print("  " + "\n  ".join(added))


if __name__ == "__main__":
    main()
