import io, json, zipfile, hashlib, os, sys
root = r"D:\LocalExile-warrant"
mod  = os.path.join(root, "mod", "warrant")
out  = os.path.join(root, "dist")
os.makedirs(out, exist_ok=True)
man  = json.load(io.open(os.path.join(mod, "mod.json"), encoding="utf-8"))
name = "%s-%s" % (man["id"], man["version"])
zip_path = os.path.join(out, name + ".zip")
dll = r"C:\Users\123\AppData\Local\Temp\warrant-release\warrant.dll"

# What goes into Mods/Binaries/warrant/: the built assembly beside what the Gateway reads, no README, no sources.
entries = [("warrant.dll", dll)]
for f in ("mod.json", "settings.json", "panel.html"):
    entries.append((f, os.path.join(mod, f)))

with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for arc, src in entries:
        z.write(src, arc)

data = open(zip_path, "rb").read()
print("zip     ", zip_path)
print("bytes   ", len(data))
print("sha256  ", hashlib.sha256(data).hexdigest().upper())
with zipfile.ZipFile(zip_path) as z:
    for i in z.infolist():
        print("  %-16s %7d" % (i.filename, i.file_size))
