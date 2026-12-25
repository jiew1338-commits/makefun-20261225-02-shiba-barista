#!/usr/bin/env python3
import os, shutil
from pathlib import Path
here = Path(__file__).resolve().parent
out = Path(os.environ.get("ENTRY_OUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
shutil.copy(here / "entry.png", out / "entry.png")
print((out / "entry.png").stat().st_size)
