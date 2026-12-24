# %% [markdown]
# # Dubai move-in costs: starter notebook
#
# Every payment a tenant makes before getting the keys to a rented home in Dubai, with its source, and whether it
# comes back. Made by [Taza](https://taza.ae/).
#
# GitHub (calculator, Python and JavaScript libraries): [taza-ae/dubai-move-in-costs](https://github.com/taza-ae/dubai-move-in-costs) ·
# Map of Dubai homes: [taza.ae](https://taza.ae/)
#
# *Information from public sources, not legal or financial advice. Deposit and commission are customs and can be
# negotiated.*

# %%
import glob
import json
import math

import matplotlib.pyplot as plt
import pandas as pd

pd.set_option("display.max_colwidth", 80)
RELEASE = "v1.0.3"
RAW = f"https://raw.githubusercontent.com/taza-ae/dubai-move-in-costs/{RELEASE}"


def find(name, folder=""):
    hits = glob.glob(f"/kaggle/input/**/{name}", recursive=True)
    return hits[0] if hits else f"{RAW}/{folder}{name}"


records = pd.read_csv(find("records.csv"))
in_force = records[records["effective_to"].isna()].set_index("id")
v = lambda rid: json.loads(in_force.loc[rid, "value"])
records[["id", "title", "basis", "stage", "bucket", "effective_from", "effective_to"]]

# %% [markdown]
# ## Three examples
#
# The same arithmetic as the libraries on GitHub, written out with pandas: amounts rounded half up to fils.

# %%
def r2(x):
    return math.floor(x * 100 + 0.5 + 1e-9) / 100


def before_keys(rent, home="flat", furnished=False, cheques=4, broker=True, ejari="online", meter="small"):
    parts = {
        "First rent cheque": (r2(rent / cheques), "rent"),
        "Security deposit": (r2(rent * v("deposit.security")["furnished" if furnished else "unfurnished"]), "returned"),
        "Commission + VAT": (r2(r2(rent * v("agency.commission")) * 1.05) if broker else 0.0, "spent"),
        "Ejari": (v("ejari.registration")[ejari], "spent"),
        "DEWA deposit": (v("dewa.security_deposit")[home], "returned"),
        "DEWA activation": (v("dewa.activation")[meter + "_meter"], "spent"),
    }
    return pd.DataFrame([(k, a, b) for k, (a, b) in parts.items()], columns=["payment", "AED", "bucket"])


examples = {
    "A flat 85k, 4 cheques, broker": before_keys(85000),
    "B studio 60k furnished, 12 cheques, owner": before_keys(60000, furnished=True, cheques=12, broker=False, ejari="trustee_centre"),
    "C villa 240k, 1 cheque, broker": before_keys(240000, home="villa", cheques=1, meter="large"),
}
summary = pd.DataFrame({k: d.groupby("bucket")["AED"].sum() for k, d in examples.items()}).T[["rent", "returned", "spent"]]
summary["total"] = summary.sum(axis=1)
summary  # A: 32,295.25 · B: 13,375.00 · C: 269,107.75

# %%
share = summary[["rent", "returned", "spent"]].div(summary["total"], axis=0) * 100
ax = share.plot.barh(stacked=True, figsize=(9, 3), color=["#4878b8", "#3a9e83", "#d06a3c"])
ax.set_xlabel("% of the money paid before the keys")
ax.legend(["rent paid ahead", "comes back", "gone"], loc="lower center", bbox_to_anchor=(0.5, -0.6), ncol=3)
ax.invert_yaxis()
plt.title("Source: Taza (https://taza.ae), dubai-move-in-costs", fontsize=9, loc="left")
plt.show()

# %% [markdown]
# ## Getting a deposit back
#
# A money claim at the Rental Disputes Center costs 3.5% of the claim, at least AED 500 and at most 15,000, plus
# process service, knowledge and innovation fees.

# %%
fee = v("rdc.money_claim_fee")
claim = lambda amt: min(fee["max"], max(fee["min"], amt * fee["rate"])) + fee["process_service"] + fee["knowledge"] + fee["innovation"]
pd.DataFrame({"deposit": [3000, 4250, 6000, 14286, 30000]}).assign(claim_fee=lambda d: d["deposit"].map(claim),
                                                                   share=lambda d: (d["claim_fee"] / d["deposit"] * 100).round(1))
