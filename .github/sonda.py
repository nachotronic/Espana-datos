import io, json, re, zipfile, requests
s = requests.Session(); s.headers["User-Agent"] = "Mozilla/5.0 (X11; Linux x86_64) espana-datos"
def g(u, **k):
    print("=" * 20, u, flush=True)
    try:
        r = s.get(u, timeout=240, **k); print("HTTP", r.status_code, r.headers.get("content-type"), len(r.content)); return r
    except Exception as e:
        print("ERR", e)
if 0: r = g("https://nap.dgt.es/datex2/v3/miterd/EnergyInfrastructureTablePublication/electrolineras.xml")
if 0:
    t = r.text; print(t[:4000]); print("sites", t.count("energyInfrastructureSite>"))
    i = t.find("energyInfrastructureSite", 6000); print(t[i:i+6000])
r = g("https://forest-fire.emergency.copernicus.eu/downloads/data.request.form/effis_layer.zip")
if r is not None and r.ok and r.content[:2] == b"PK":
    z = zipfile.ZipFile(io.BytesIO(r.content)); print(z.namelist())
    import geopandas as gpd
    open("/tmp/e.zip", "wb").write(r.content)
    df = gpd.read_file("/vsizip//tmp/e.zip/effis_layer/modis.ba.poly.shp"); print(z.read("effis_layer/readme.txt").decode(errors="replace")[:3000])
    print(df.columns.tolist(), len(df), df.crs); es = df[df["COUNTRY"] == "ES"] if "COUNTRY" in df else df
    print(len(es)); print(es.drop(columns="geometry").head(10).to_string()); print(es.drop(columns="geometry").describe(include="all").to_string()[:3000])
    for c in es.columns:
        if "DATE" in c.upper(): print(c, es[c].astype(str).str[:4].value_counts().sort_index().to_dict())
for u in ["https://sdi.eea.europa.eu/catalogue/srv/api/records/30e5d599-6bc1-408d-9e65-a10e433b81ef/formatters/json",
          "https://www.eea.europa.eu/en/datahub/datahubitem-view/c3858959-90da-4c1b-b9ca-492db0e514df"]:
    r = g(u)
    if r is not None: print(sorted(set(re.findall(r'https?://[^"\\ <>]+', r.text)))[:120])
for q in ["SELECT TABLE_CATALOG, TABLE_SCHEMA, TABLE_NAME FROM [WISE_BWD].INFORMATION_SCHEMA.TABLES",
          "SELECT TABLE_CATALOG, TABLE_SCHEMA, TABLE_NAME FROM [AirQualityStatistics].INFORMATION_SCHEMA.TABLES",
          "SELECT TABLE_CATALOG, TABLE_SCHEMA, TABLE_NAME FROM [AirQualityDataFlows].INFORMATION_SCHEMA.TABLES",
          "SELECT name FROM sys.databases"]:
    r = g("https://discodata.eea.europa.eu/sql", params={"query": q, "p": 1, "nrOfHits": 300})
    if r is not None: print(r.text[:5000])
r = g("https://forest.discomap.eea.europa.eu/arcgis/rest/services/EUROGEO/AirQualityStatistics/MapServer?f=json")
if r is not None: print(r.text[:3000])
r = g("https://re.jrc.ec.europa.eu/api/v5_3/PVcalc?lat=40.4&lon=-3.7&peakpower=1&loss=14&optimalangles=1&outputformat=json")
if r is not None: print(r.text[:300])
r = g("https://sedeaplicaciones.minetur.gob.es/ServiciosRESTCarburantes/PreciosCarburantes/EstacionesTerrestres/")
if r is not None and r.ok: j = r.json(); print(len(j.get("ListaEESSPrecio", [])), j["ListaEESSPrecio"][0])
