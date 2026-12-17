#!/usr/bin/env python3
"""Every Founders' Deep boss alone, careless against smart, normal and heroic (combat/encounters/founders_deep.py).

    PYTHONPATH=. python3 tools/sim_founders_deep.py [--fights 8] [--only "The Pallbearers"] [--skip-heroic]

The same harness, parties and targets as tools/sim_lapidary.py.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import sim_lapidary as S  # noqa: E402

S.BOSSES = [("Excavation-Master Dorran Teague", 21), ("The Bound Herald", 22), ("The Pallbearers", 23),
            ("Lady Ermina Vael", 24), ("Founder Casimir Ardenne", 25)]
S.HEROIC_ONLY = [("The Sexton", 24)]
S.ZONE = "The Founders' Deep"

if __name__ == "__main__":
    sys.exit(S.main())
