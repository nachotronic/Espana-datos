import io, json, re, zipfile, requests
import pandas as pd
s = requests.Session(); s.headers["User-Agent"] = "Mozilla/5.0 (X11; Linux x86_64) espana-datos"
def g(u, **k):
    print("=" * 20, u, flush=True)
    try:
        r = s.get(u, timeout=300, **k); print("HTTP", r.status_code, r.headers.get("content-type"), len(r.content)); return r
    except Exception as e:
        print("ERR", e)
B = "https://www.miteco.gob.es/content/dam/miteco/es/calidad-y-evaluacion-ambiental/sgalsi/atm%c3%b3sfera-y-calidad-del-aire/evaluaci%c3%b3n-2024/"
r = g(B + "Metainformacion_2024.xlsx")
if r is not None and r.ok:
    x = pd.read_excel(io.BytesIO(r.content), sheet_name=None)
    for k, v in x.items(): print("SHEET", k, v.shape); print(v.head(8).to_string()[:3000])
r = g(B + "Datos_DD_2024.zip")
if r is not None and r.ok and r.content[:2] == b"PK":
    z = zipfile.ZipFile(io.BytesIO(r.content)); n = z.namelist(); print(len(n), n[:40])
    for f in n[:2]:
        print("FILE", f); print(z.read(f)[:1500].decode("latin-1"))
for y in (2015, 2019, 2023):
    r = g(f"https://www.miteco.gob.es/es/calidad-y-evaluacion-ambiental/temas/atmosfera-y-calidad-del-aire/evaluacion-y-datos-de-calidad-del-aire/datos/datos-oficiales-{y}.html")
    if r is not None and r.ok: print(sorted(set(re.findall(r'href="([^"]+\.(?:zip|xlsx|xls|csv))"', r.text))))
r = g("https://www.miteco.gob.es/es/calidad-y-evaluacion-ambiental/temas/atmosfera-y-calidad-del-aire/evaluacion-y-datos-de-calidad-del-aire/datos.html")
if r is not None and r.ok: print(sorted(set(re.findall(r'href="([^"]+datos[^"]*)"', r.text)))[:80])
r = g("https://discodata.eea.europa.eu/sql", params={"query": "SELECT TABLE_CATALOG, TABLE_SCHEMA, TABLE_NAME FROM [WISE_BWD].INFORMATION_SCHEMA.TABLES", "p": 1, "nrOfHits": 300})
if r is not None: print(r.text[:300])
r = g("https://energia.serviciosmin.gob.es/ServiciosRESTCarburantes/PreciosCarburantes/EstacionesTerrestres/", headers={"Accept": "application/json"})
if r is not None and r.ok: j = r.json(); print(len(j.get("ListaEESSPrecio", [])), j["ListaEESSPrecio"][0])
r = g("https://energia.serviciosmin.gob.es/ServiciosRESTCarburantes/PreciosCarburantes/EstacionesTerrestresHist/01-12-2026", headers={"Accept": "application/json"})
if r is not None and r.ok: j = r.json(); print(len(j.get("ListaEESSPrecio", [])))
