# Rough georeferencing of conflict events dated 1848 or earlier.
# Run from the repository root. Coordinates are approximate, read from place names.
# radius_km is the location uncertainty.
import pandas as pd, geopandas as gpd
from shapely.geometry import Point

K = "Knetsch 2018, Sunland Tribune vol. 26, art. 10"
rows = [
 # id, date, date_precision, place, lat, lon, radius_km, type, status, source, note
 ("E1", "1843-06", "month", "Hague house near San Felasco Hammock, Alachua Co.", 29.76, -82.47, 8,
  "attack", "reported", K + ", fn 3 (Tallahassee Sentinel, 13 Jun 1843)",
  "Two Indians attacked Mrs. Hague at home; reported from Newnansville."),
 ("E2", "1844-02", "month", "12 miles west of St. Andrews Bay, near Choctawhatchee Bay, Panhandle", 30.20, -85.95, 25,
  "murder report", "reported, place uncertain", K + ", fn 4 (Tallahassee Sentinel, 6 Feb 1844)",
  "Murder of one man and a negro woman by renegade Creeks. Report date, not event date."),
 ("E3", "1844-08", "month", "Settlements east of Tampa (Alafia, Simmons Hammock, Thonotosassa)", 27.93, -82.35, 30,
  "rumor", "rumor, attributed to Levy's supporters", K + ", fn 9-10 (Worth to Montgomery, 5 Aug 1844)",
  "Rumors of renewed war; Sprague called them fabricated."),
 ("E4", "1845-07", "month", "Tampa / Fort Brooke", 27.95, -82.46, 50,
  "rumor", "fabricated (Worth)", K + ", fn 16 (Worth to Belknap, 7 Jul 1845)",
  "Indian story brought by a member of the surveyor's party; Worth said it was false in every particular."),
 ("E5", "1856-03", "range (Mar-May 1856)", "Sarasota and Bradenton areas", 27.40, -82.55, 30,
  "attacks", "outside window (Third Seminole War)", "Ah-Tah-Thi-Ki Museum, War Timeline (entry 1856, MAR - MAY)",
  "Earlier version of this row used 1845-03. That date belongs to the neighbouring entry (Florida becomes a state)."),
 ("E6", "1847-07", "month", "Lake Istokpoga, Highlands Co.", 27.38, -81.28, 15,
  "mistreatment report", "reported", K + ", fn 23 (Office of Indian Affairs letter, 19 Jul 1847)",
  "Indians camped at the lake reportedly mistreated Mr. Hancock's slave."),
 ("E7", "1856", "year (spring, inferred from text order)", "Whitaker home (Whittaker/Snell premises), Sarasota Bay", 27.33, -82.55, 10,
  "attack", "outside window (Third Seminole War)", "Lesley 1967 (Manatee County Historical Society address); Bradenton Times 2015",
  "Home burned, hired hand Owen killed. After the 31 Mar 1856 Braden Castle attack."),
 ("E8", "1856-03-31", "day", "Braden Castle (Dr. Braden's residence), Manatee River", 27.49, -82.55, 5,
  "raid", "outside window (Third Seminole War)", "Lesley 1967; Bradenton Times 2015",
  "Raid on Braden's house; people and mules taken. House not burned."),
 ("E9", "1846-1847", "range", "Not located (wagon masters, mail riders)", None, None, None,
  "attack reports", "reported, no place", K + ", text before fn 23 (1846-47 passage)",
  "General reports of attacks on wagon masters and mail riders. No place given."),
]
cols = ["id", "date", "date_precision", "place", "lat", "lon", "radius_km", "type", "status", "source", "note"]
df = pd.DataFrame(rows, columns=cols)

# Township and range containing each point, and townships within the uncertainty radius
tr = gpd.read_file("data/plss/fgdl_plss_tr_2004.shp")
pts = df.dropna(subset=["lat"]).copy()
g = gpd.GeoDataFrame(pts, geometry=[Point(x, y) for x, y in zip(pts.lon, pts.lat)], crs=4326).to_crs(tr.crs)
j = gpd.sjoin(g, tr[["LABEL", "geometry"]], how="left", predicate="within")
# Points in water or off the layer take the nearest township and are flagged
nr = gpd.sjoin_nearest(g, tr[["LABEL", "geometry"]], how="left")[["id", "LABEL"]].drop_duplicates("id")
j = j[["id", "LABEL"]].merge(nr.rename(columns={"LABEL": "nearest"}), on="id")
j["township_range_is_nearest"] = j.LABEL.isna()
j["LABEL"] = j.LABEL.fillna(j.nearest)
df = df.merge(j[["id", "LABEL", "township_range_is_nearest"]].rename(columns={"LABEL": "township_range"}), on="id", how="left")
n = [int(tr.intersects(r.geometry.buffer(r.radius_km * 1000)).sum()) for _, r in g.iterrows()]
df = df.merge(pd.DataFrame({"id": g.id.values, "n_townships_in_radius": n}), on="id", how="left")
df["in_window_1848"] = df.date.map(lambda d: "unknown" if d == "unknown" else "yes" if int(d[:4]) <= 1848 else "no")

df.to_csv("data/conflict/events_1842_1848.csv", index=False)
p = df.dropna(subset=["lat"])
print(df[["id", "date", "place", "township_range", "radius_km", "n_townships_in_radius", "status"]].to_string())
