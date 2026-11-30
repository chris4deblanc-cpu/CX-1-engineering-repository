# CX-1 Engineering — R000 starter
Engineering repository starter. This repository is currently public. Keep proprietary reference files in private storage. No aircraft geometry is generated or released. `requirements/baseline.md` is the historical migration source; `parameters/aircraft.yaml` is a provisional index, not approved dimensions. Benchmark pending.

## Setup (Codex or workstation)
Use Python 3.11–3.13 where compatible with the pinned wheels; tested interpreter version is recorded in reports/test_report.txt. Install with `python -m pip install -r requirements.txt`. Run `python -m pytest -q`. Run `python tools/smoke_cad.py` for an independent non-aircraft solid/STEP check. Run `python tools/inspect_benchmark.py PATH_TO_STL --output reports/benchmark.json` after supplying the immutable reference. Raw coordinates have unknown units until owner confirms; the report never writes the source or fixes the mesh. The STL is not included. Do not publish proprietary files.

## Next milestone
Confirm benchmark units, configuration, datums, component boundaries and acceptable fit tolerances. Approve the manifest and measured data before reconstructing surfaces or designing the wing box. Keep generated artifacts out of routine commits; use private large-file storage for the reference if needed. Work in development branches and review changes before merging.
