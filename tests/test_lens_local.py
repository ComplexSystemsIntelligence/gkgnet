import hashlib
from importlib import resources

import numpy as np
import pandas as pd
import pytest

from gkgnet import datasets as ds
from gkgnet import local, sql
from gkgnet.lens import Lens, custom_lens, sdg_lens


@pytest.fixture(scope="module")
def toy():
    # code 1 -> groups {1,2}; code 2 -> {2}; code 3 -> {3}; code 4 -> {1,3}
    return custom_lens("toy", {"A": [1, 4], "B": [1, 2], "C": [3, 4]})


def test_article_mapping_induced(toy):
    k, sm, uu = toy.article([1])
    assert k == [1] and sm == 0b011 and uu == [0b011]          # A and B only through code 1
    assert not Lens.pair_supported(1, 2, uu)
    k, sm, uu = toy.article([1, 2])                              # B also explained by code 2
    assert sm == 0b011 and uu == []
    assert Lens.pair_supported(1, 2, uu)
    k, sm, uu = toy.article([1, 3, 99])                          # 99 outside the lens is dropped
    assert k == [1, 3] and sm == 0b111 and uu == [0b011]
    assert Lens.pair_supported(1, 3, uu) and Lens.pair_supported(2, 3, uu)


def test_masks_and_lookup(toy):
    assert Lens.bits(0b10101) == [1, 3, 5]
    assert Lens.mask_of([1, 3, 5]) == 0b10101
    L = toy.lookup_array()
    assert L[1] == 0b011 and L[4] == 0b101 and L[0] == 0
    assert toy.group_codes([3]) == [3, 4]


def test_sdg_lens_shape():
    lens = sdg_lens()
    assert lens.n_groups == 17 and len(lens.codes) == 1120 and len(lens.mapping) == 1601
    assert sum(1 for m in lens.masks.values() if bin(m).count("1") > 1) > 300


def test_invalid_lens():
    with pytest.raises(ValueError):
        custom_lens("bad", {f"g{i}": [i] for i in range(1, 70)})


def test_local_equals_bigquery_on_real_sample():
    """The pandas twin reproduces the BigQuery aggregates of the bundled article sample exactly."""
    lens = sdg_lens()
    arts = ds.articles()
    ref = ds.sample_reference()
    th = dict(hs_world=1, hs_region=1, te=1, ce_all=1, ce_group=1)
    out = local.aggregate(arts, lens, thresholds=th)
    key = ["kind", "p", "a", "b", "c"]
    ref["b"] = ref["b"].astype(int)
    m = ref.merge(out, on=key, how="outer", suffixes=("_bq", "_py"), indicator=True)
    assert (m["_merge"] == "both").all(), m[m["_merge"] != "both"].head()
    assert (m["n_bq"] == m["n_py"]).all()
    assert np.allclose(m["m_bq"], m["m_py"], atol=1e-9) and np.allclose(m["x_bq"], m["x_py"], atol=1e-9)


def test_sample_masks_match_bigquery():
    raw = ds.long_table("sample")
    ar = raw[raw["kind"] == "ar"]
    arts = ds.articles()
    assert (arts["sm"].to_numpy() == ar["b"].to_numpy()).all()
    assert (np.array([len(u) for u in arts["uu"]]) == ar["x"].to_numpy()).all()


def test_articles_from_gkg_raw_records():
    lens = sdg_lens()
    raw = pd.DataFrame({
        "DATE": [20261125101500, 20261125111500],
        "Themes": ["WB_139_SANITATION;WB_137_WATER;TAX_FNCACT", "ENV_SOLAR;WB_507_ENERGY_AND_EXTRACTIVES"],
        "Locations": ["1#Hungary#HU#HU#47#20#HU;4#Paris, France#FR#FR11#48.8#2.3#-1", "3#Austin, Texas#US#USTX#30#-97#1"],
        "V2Tone": ["-1.5,2,3.5,5,20,0,300", "2.0,3,1,4,10,0,200"],
    })
    fr = local.articles_from_gkg(raw, lens)
    assert fr.loc[0, "k"] == [137, 139] and fr.loc[0, "cs"] == ["FR", "HU"]
    assert fr.loc[1, "cs"] == ["US"] and fr.loc[0, "tone"] == -1.5
    assert fr.loc[0, "sm"] == lens.masks[137] | lens.masks[139]


def test_manifest_checksums():
    man = ds.manifest()
    for name, meta in man["files"].items():
        data = (resources.files("gkgnet") / "data" / name).read_bytes()
        assert hashlib.sha256(data).hexdigest() == meta["sha256"]
        kinds = ds._long(name)["kind"].value_counts().to_dict()
        assert kinds == meta["kinds"]


def test_packaged_extraction_sql_is_what_ran():
    lens = sdg_lens()
    shipped = (resources.files("gkgnet") / "data" / "sql" / "extract.sql").read_text().strip()
    built = sql.lens_materialize_sql("galvanized-yeti-143006.gdelt_pilot.sdg_articles_2511_2611", lens,
                                     "2025-11-01", "2026-11-29")
    assert shipped == built.strip()
