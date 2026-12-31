from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import xml.etree.ElementTree as ET
import re

ROOT = Path(__file__).resolve().parents[1]
ERRORS = []
TOTAL = 0


def check(condition, message):
    global TOTAL
    TOTAL += 1

    if condition:
        print(f"PASS: {message}")
    else:
        ERRORS.append(message)
        print(f"FAIL: {message}")


def read(relative):
    return (ROOT / relative).read_text(encoding="utf-8")


class PageParser(HTMLParser):

    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []
        self.headings = []
        self.main_count = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)

        if "id" in attrs:
            self.ids.append(attrs["id"])

        if tag == "main":
            self.main_count += 1

        for attr in ("href", "src"):
            if attrs.get(attr):
                self.links.append(attrs[attr])


print("\n=== EXPERIENCIA PROFISSIONAL ===")

experience = read("experiencia.html")

check(
    "2023 \u2014 2025</div><h2>Prefeitura de Rio Claro" in experience,
    "Periodo da Prefeitura corrigido"
)

check(
    "2022 \u2014 2024</div><h2>Prefeitura de Rio Claro" not in experience,
    "Periodo anterior removido"
)

check(
    "MAR 2026 \u2014 ATUAL</div><h2>Meu CPD" in experience,
    "Periodo do Meu CPD preservado"
)

check(
    "ATUAL NO PORTF" not in experience,
    "Observacao editorial antiga removida"
)

check(
    "Conferir cargos e datas" not in experience,
    "Instrucao editorial removida"
)

print("\n=== CYBERLAB ===")

lab = read("laboratorio.html")

required = [
    "<h1>CyberLab</h1>",
    "Intel Core i5-2400",
    "Intel Core i5-12450H",
    "Proxmox VE 9.3.1",
    "MGMT",
    "AD",
    "ENDPOINTS",
    "LAB-VUL",
    "DMZ",
    "REDTEAM",
    "SOC",
    "LINUX",
    "MALWARE-LAB",
    "VM 900",
    "VM 901",
    "Samba AD",
    "Wazuh",
    "Greenbone",
    "REMnux",
    "FLARE-VM",
    "19</strong>",
    "labs/cyberlab"
]

for item in required:
    check(item in lab, f"Conteudo presente: {item}")

obsolete = [
    "LAB-CORP",
    "LAB-RED",
    "LAB-SOC",
    "corp.test",
    "vmware-security-lab",
    "Ambiente pessoal de treinamento",
    "automaticamente dominadas"
]

for item in obsolete:
    check(item.lower() not in lab.lower(),
          f"Conteudo obsoleto ausente: {item}")

check(
    "Gateway secund" in lab and "planejado" in lab,
    "Gateway secundario identificado como planejado"
)

check(
    "Segmento independente" in lab,
    "Malware Lab identificado como independente"
)

print("\n=== HTML E LINKS LOCAIS ===")

for filename in (
    "experiencia.html",
    "laboratorio.html"
):
    parser = PageParser()
    parser.feed(read(filename))

    check(
        parser.main_count == 1,
        f"{filename}: elemento main unico"
    )

    check(
        len(parser.ids) == len(set(parser.ids)),
        f"{filename}: IDs sem duplicidade"
    )

    for link in parser.links:
        parsed = urlsplit(link)

        if parsed.scheme or parsed.netloc:
            continue

        if parsed.path:
            target = (
                (ROOT / filename).parent /
                unquote(parsed.path)
            ).resolve()

            check(
                target.exists(),
                f"{filename}: {link}"
            )

        elif parsed.fragment:
            check(
                parsed.fragment in parser.ids,
                f"{filename}: ancora {link}"
            )

print("\n=== DOCUMENTACAO TECNICA ===")

docs = ROOT / "labs" / "cyberlab"

required_docs = [
    "README.md",
    "ARCHITECTURE.md",
    "INVENTORY.md",
    "NETWORK.md",
    "VALIDATION.md",
    "ROADMAP.md",
    "CHANGELOG.md"
]

for name in required_docs:
    path = docs / name

    check(
        path.is_file() and path.stat().st_size > 0,
        f"Documento presente: {name}"
    )

    if not path.is_file():
        continue

    content = path.read_text(encoding="utf-8")

    for link in re.findall(
        r"\[[^\]]+\]\(([^)]+)\)", content
    ):
        parsed = urlsplit(link)

        if parsed.scheme or parsed.netloc:
            continue

        if not parsed.path:
            continue

        target = (
            path.parent / unquote(parsed.path)
        ).resolve()

        check(
            target.exists(),
            f"{name}: link {link}"
        )

roadmap = read("labs/cyberlab/ROADMAP.md")

phases = re.findall(
    r"^\|\s*(\d{2})\s*\|",
    roadmap,
    flags=re.MULTILINE
)

check(
    phases == [f"{n:02d}" for n in range(1, 20)],
    "Roadmap completo e ordenado: 19 fases"
)

print("\n=== GALERIA ===")

gallery = ROOT / "assets" / "img" / "labs" / "cyberlab"

for directory in (
    "hardware",
    "topology",
    "virtualization",
    "network",
    "security",
    "evidence"
):
    check(
        (gallery / directory / ".gitkeep").is_file(),
        f"Diretorio preparado: {directory}"
    )

check(
    lab.count("CYBERLAB-GALLERY-START") == 1,
    "Marcador inicial da galeria"
)

check(
    lab.count("CYBERLAB-GALLERY-END") == 1,
    "Marcador final da galeria"
)

check(
    lab.index("CYBERLAB-GALLERY-START") <
    lab.index("CYBERLAB-GALLERY-END"),
    "Ordem dos marcadores da galeria"
)

css = read("laboratorio-extra.css")

check(
    css.count("{") == css.count("}"),
    "CSS: chaves balanceadas"
)

check(
    ".lab-gallery" in css,
    "CSS da galeria presente"
)

check(
    ".lab-topology" in css,
    "CSS da topologia presente"
)

print("\n=== COMPATIBILIDADE E SITEMAP ===")

old = read("labs/vmware-security-lab/index.html")

check(
    "../../laboratorio.html" in old,
    "URL antiga direciona para o CyberLab"
)

old_readme = read("labs/vmware-security-lab/README.md")

check(
    "../cyberlab/README.md" in old_readme,
    "README antigo direciona para a documentacao nova"
)

tree = ET.parse(ROOT / "sitemap.xml")

ns = {
    "s": "http://www.sitemaps.org/schemas/sitemap/0.9"
}

urls = [
    item.text
    for item in tree.findall(".//s:loc", ns)
]

check(
    "https://alisonagomez.github.io/laboratorio.html" in urls,
    "Laboratorio presente no sitemap"
)

check(
    "https://alisonagomez.github.io/experiencia.html" in urls,
    "Experiencia presente no sitemap"
)

check(
    not any("vmware-security-lab" in url for url in urls),
    "URL obsoleta removida do sitemap"
)

check(
    len(urls) == len(set(urls)),
    "Sitemap sem URLs duplicadas"
)

print("\n=== RESULTADO FINAL ===")
print(f"Verificacoes: {TOTAL}")
print(f"Aprovadas: {TOTAL - len(ERRORS)}")
print(f"Falhas: {len(ERRORS)}")

if ERRORS:
    print("\nFalhas encontradas:")

    for error in ERRORS:
        print(f"- {error}")

    raise SystemExit(1)

print("CYBERLAB: VALIDACAO APROVADA")