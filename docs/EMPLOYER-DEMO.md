# Employer demo: numerical accuracy and simulation limitations

Run `python convergence_study.py --csv timestep-study.csv` and `python -m unittest discover -s tests -v`.

**Problem:** A graph can look plausible even when its numerical integration is sensitive to timestep.

**Method:** Run the same educational one-dimensional model at five distinct timesteps, compare apogee and flight duration, and record differences relative to the finest computed timestep. Export CSV for inspection.

**Interpretation:** Smaller differences indicate numerical stabilization under this particular model, not accuracy against real rocket flight. The explicit Euler method, fixed mass, constant-density atmosphere, and lack of measured reference data remain significant limitations.

**Interview walkthrough:** Explain the force balance, drag direction, how explicit Euler advances state, why convergence matters, and how independent measured telemetry would validate the model.

**Evidence to capture personally:** Test output, CSV, version, parameter change, and a concise description of one change you implemented or reviewed. Disclose AI assistance accurately; do not represent this as the owner's original academic capstone.
