# Builds the conflict event layer for E1, E2 and E6 from EVENTS.md and the events CSV.
# Run from the repository root. Each md table column becomes an attribute field.
import os, shutil, tempfile
import pandas as pd, geopandas as gpd
from shapely.geometry import Point

KEEP = ["E1", "E2", "E6"]
cols = ["id", "date", "location_stated", "coordinates_text", "township_range_md", "status",
        "verbatim_description", "source", "missing"]

# Parse the md table rows
rows = []
for line in open("data/conflict/EVENTS.md", encoding="utf-8"):
    if line.startswith("| E"):
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
        if cells[0] in KEEP:
            assert len(cells) == len(cols), (cells[0], len(cells))
            rows.append(cells)
md = pd.DataFrame(rows, columns=cols)

# Coordinates and township from the CSV
ev = pd.read_csv("data/conflict/events_1842_1848.csv")
ev = ev[ev.id.isin(KEEP)][["id", "lat", "lon", "radius_km", "township_range",
                           "township_range_is_nearest", "date_precision", "type"]]
df = md.merge(ev, on="id")
g = gpd.GeoDataFrame(df, geometry=[Point(x, y) for x, y in zip(df.lon, df.lat)], crs=4326)

# GeoPackage is written in a temporary folder, then copied, because writing it directly in the repo folder fails
tmp = os.path.join(tempfile.mkdtemp(), "conflict_events_e1_e2_e6.gpkg")
g.to_file(tmp, driver="GPKG", layer="conflict_events_e1_e2_e6")
shutil.copy(tmp, "data/conflict/conflict_events_e1_e2_e6.gpkg")
print(g.drop(columns="geometry")[["id", "date", "lat", "lon", "radius_km", "township_range"]])
