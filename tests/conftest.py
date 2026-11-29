import random

import pandas as pd
import pytest


def _rand_raw(n=400, seed=7):
    """Synthetic raw GKG 2.1 rows with a hierarchical WB taxonomy (137 > 1199 > 139 > 2003)."""
    rnd = random.Random(seed)
    countries = ["US", "CH", "UK", "HU", "GM", "FR"]
    rows = []
    for i in range(n):
        themes = []
        r = rnd.random()
        if r < 0.25:            # deep sanitation chain: child always brings its ancestors
            themes += ["WB_2003_SANITATION_TECHNOLOGIES", "WB_139_SANITATION_AND_WASTEWATER",
                       "WB_1199_WATER_SUPPLY_AND_SANITATION", "WB_137_WATER"]
        elif r < 0.32:          # sanitation without the technology child
            themes += ["WB_139_SANITATION_AND_WASTEWATER", "WB_1199_WATER_SUPPLY_AND_SANITATION", "WB_137_WATER"]
        elif r < 0.45:
            themes += ["WB_137_WATER", "WB_140_AGRICULTURAL_WATER_MANAGEMENT"]
        elif r < 0.52:          # agricultural water without the generic parent tag
            themes += ["WB_140_AGRICULTURAL_WATER_MANAGEMENT"]
        elif r < 0.65:
            themes += ["WB_696_PUBLIC_SECTOR_MANAGEMENT"]
        if rnd.random() < 0.3:
            themes += ["ENV_CLIMATECHANGE", "TAX_FNCACT_MINISTER"]
        if rnd.random() < 0.1:
            themes += themes[:1]  # duplicates must be removed
        locs = []
        for _ in range(rnd.randint(0, 3)):
            cc = rnd.choice(countries)
            t = 3 if cc == "US" and rnd.random() < 0.6 else rnd.choice([1, 4, 5]) if cc != "US" else rnd.choice([1, 2])
            locs.append(f"{t}#Place {cc}#{cc}#{cc}01#47.0#19.0#-123")
        if rnd.random() < 0.05:
            locs.append("4#Nowhere##XX#0#0#0")  # empty country code is dropped
        tone = round(rnd.gauss(-1, 4), 3)
        if rnd.random() < 0.03:
            tone = rnd.choice([12.5, -14.0])
        rows.append({
            "GKGRECORDID": f"20190615{i:06d}-{i}",
            "DATE": "20190615120000",
            "SourceCommonName": rnd.choice(["a.com", "b.org", "c.hu"]),
            "Themes": ";".join(themes) + (";" if themes else ""),
            "Locations": ";".join(locs),
            "V2Tone": f"{tone},1.0,2.0,3.0,4.0,5.0,300",
        })
    return pd.DataFrame(rows)


@pytest.fixture(scope="session")
def raw_gkg():
    return _rand_raw()


@pytest.fixture(scope="session")
def slim(raw_gkg):
    from gkgnet import reference as R
    return R.slim_from_raw(raw_gkg)
