"""Generate the release tables and plain-text editions before running MkDocs."""
import json
from pathlib import Path
import re
import subprocess
import sys

docs = Path("docs")
root = "https://docs.serialwombat.com/"
api = "https://broadwellconsultinginc.github.io/SerialWombatArdLib/"
fw = "https://github.com/BroadwellConsultingInc/SerialWombat/tree/main/"
def read(name):
    return json.loads(Path("data", name + ".json").read_text(encoding="utf8"))

def save(name, value):
    (docs / name).write_text(value.strip() + "\n", encoding="utf8")

modes = read("modes")
b, c, ab = map(read, ("8B", "8C", "18A_18B"))
def names(cat, image):
    lookup = {p['id']: p['name'] for p in cat['pinModes']}
    return [lookup[i] for i in image['pinModes']]

# Force a review of the prose and the cross-model mapping when releases change.
if c["images"] or len(b["images"]) != 8 or len(ab["images"]) != 1 or any(
        i["version"] != "2.2.6" for i in b["images"] + ab["images"]):
    raise ValueError("New catalog detected. Review compatibility notes and version labels.")
images = {i['name']: names(b, i) for i in b['images']}
standard = names(ab, ab['images'][0])
known = {m["name"] for m in modes}
if known != set(standard) | {"Frame Timer"} or any(set(v) - known for v in images.values()):
    raise ValueError("Check mode names against the Arduino API mapping")

table = """# Choose an SW8B firmware image

The Serial Wombat 8B stores one application image at a time. Choose a single row that contains every mode you plan to use. All eight images below are firmware **2.2.6**.

## Which image do I need?

- **Servo and analog input** work together in Default, Ultrasonic Distance or IR.
- **Button and rotary encoder** work together in Front Panel, TM1637 or Brushed Motor.
- **Servo and Debounced Input** have no shared SW8B image in this release. Consider a custom build, a second chip or an SW18AB.

| Image | Included pin modes |
|---|---|
"""
for name, items in images.items():
    table += f"| **{name}** | {', '.join(items)} |\n"
table += f"""
## Change the application

Use WombatPanel's **Download New Firmware** command to select an image for the detected chip. Follow the [user guide](resources.md) for wiring, updating and recovery. After programming, reconnect and verify a required pin mode. A version number alone cannot identify the image.

[SW8B release files and catalog]({fw}SerialWombat8B/releases/latest) · [Custom builds](https://youtu.be/cxfktizCmNE) · [Compare all chips](modes.md)
"""
save("firmware.md", table)

table = """# Pin mode compatibility

Find the mode first, then check the image and open the Arduino class reference. A dash means the mode is absent from the listed builds. Some options require particular pins or firmware features.

**SW8B** and **SW18AB** use the 2.2.6 release catalogs. **SW4B** reflects the firmware handlers. **SW8C** shows source settings only. Its catalog snapshot contains no downloadable application. Confirm the installed build before choosing a board.

| Pin mode and Arduino API | SW4B | SW8B images | SW8C source | SW18AB Standard |
|---|---|---|---|---|
"""
for mode in modes:
    name = mode["name"]
    matches = [k for k,v in images.items() if name in v]
    mode["sw8b_images"] = matches
    mode["sw18ab"] = {"Counter":"Catalog only","Frame Timer":"Source only"}.get(name, "Yes" if name in standard else "—")
    links = [f"[{k}]({api}{path})" for k,path in mode["api"]]
    if name in ("MAX7219 Matrix","I2C Controller"):
        links = ["Raw packets via " + links[0]]
    label = "All eight" if len(matches)==8 else ", ".join(matches) or ("Custom only" if name=="Charlieplex" else "—")
    table += f"| **{name}**<br>{'<br>'.join(links)} | {mode['sw4b']} | {label} | {mode['sw8c']} | {mode['sw18ab']} |\n"
table += f"""
## Check these exceptions

SW18AB lists Counter (mode 9) in the catalog, but the common dispatcher lacks that handler. High Speed Counter (mode 30) has its own API. Frame Timer (mode 21) appears in the source but is missing from the catalog. Verify these two exceptions on the intended hardware.

[SW4B handlers]({fw}SerialWombat4A_4B/Wombat16F15214.X/protocol.c) · [SW8B images](firmware.md) · [SW8C build settings]({fw}SerialWombat8C/SerialWombat8CApp/User/swFeatureEnable.h) · [SW18AB catalog]({fw}SerialWombat18A_18B/releases/latest) · [Dispatcher]({fw}SerialWombatPinModes/protocolCommon.c)
"""
save("modes.md", table)
save("compatibility.json", json.dumps(dict(releases={"SW8B":"2.2.6","SW18AB":"2.2.6"},sw8c_basis="source only",api_base=api,modes=modes),indent=2,ensure_ascii=False))
pages = sorted(docs.glob("*.md"),key=lambda p:(p.stem!="index",p.name))
index = ["# Serial Wombat documentation", "", "Firmware availability depends on chip, image and version.", ""]
full = []
for p in pages:
    raw = p.read_text(encoding="utf8")
    url = root if p.stem=="index" else root+p.stem+"/"
    index.append(f"- [{raw.splitlines()[0][2:]}]({url})")
    raw = re.sub(r'\(([a-z-]+)\.md\)',r'('+root+r'\1/)',raw)
    raw = re.sub(r'\((llms[^)]+|compatibility.json)\)',r'('+root+r'\1)',raw)
    full.append(re.sub(r'</?div[^>]*>', '', raw))
index.extend(["",f"[Combined Markdown]({root}llms-full.txt)",f"[Firmware data]({root}compatibility.json)"])
save("llms.txt","\n".join(index))
save("llms-full.txt","\n\n---\n\n".join(full))
save("robots.txt","User-agent: *\nAllow: /\nSitemap: "+root+"sitemap.xml")
subprocess.run([sys.executable,"-m","mkdocs","build","--strict"],check=True)
