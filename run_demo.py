import matplotlib
matplotlib.use("Agg")


def save(fig, out):
    import matplotlib.pyplot as plt
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["svg.hashsalt"] = "portfolio"
    fig.savefig(out / "overview.svg", metadata={"Date": None})
    plt.close(fig)

from spatial import align_spots
import numpy as np
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
rng=np.random.default_rng(42)
ids=[f"spot_{i:03d}" for i in range(320)]
xy=pd.DataFrame({"x":rng.uniform(0,1,320),"y":rng.uniform(0,1,320)},index=ids)
expr=pd.DataFrame({"feature":xy.x*2+xy.y+rng.normal(0,.15,320)},index=ids)
expr,coord,qc=align_spots(expr,xy.sample(frac=1,random_state=42))
out=Path("examples/output");out.mkdir(parents=True,exist_ok=True);pd.DataFrame([qc]).to_csv(out/"alignment_qc.csv",index=False)
fig,ax=plt.subplots(figsize=(6,5),layout="constrained");p=ax.scatter(coord.x,coord.y,c=expr.feature,cmap="viridis",s=32);fig.colorbar(p,ax=ax,label="Synthetic feature value");ax.set(aspect="equal",title="Exact-ID spatial expression overlay",xlabel="x",ylabel="y")
save(fig,out)
