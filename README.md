# Rocket Flight and Telemetry Simulator

## Interactive technical simulation — start here

**[Download/open the browser simulation source](docs/simulation.html)** · [Unified five-mission workbench](https://github.com/DynamicConstructor/DynamicConstructor/blob/main/docs/index.html)

For a no-install local demo, download the HTML file (use GitHub's download/raw-file control), then open the saved file in a modern browser. Alternatively, clone this repository and open `docs/simulation.html`. GitHub's source viewer does not execute the HTML. No server, external packages, or paid CI is needed.

Select a mission, fixture tier and mode, then start. Inspect fictional evidence, answer three technical objectives, submit for automatic scoring and export a JSON report. Training/demo mode includes explanations; assessment mode withholds them until submission. Each mission also links to a separate real coding extension in its source repository. Higher tiers vary evidence parameters in this initial release; original advanced coding scenarios are still to be added.

The simulation is safe for static hosting: no real targets, live SQL execution, untrusted HTML rendering or external network requests. Intentionally vulnerable original exercises remain local-only. Browser scores are self-reported, not identity-verified or evidence of independent authorship. No personal completion is claimed.


### Employer-review enhancement: numerical convergence study

`convergence_study.py` measures how timestep selection affects the simplified Euler-model output. Numerical consistency is not flight-data validation.

```bash
python convergence_study.py --csv timestep-study.csv
python -m unittest discover -s tests -v
```

**Walkthrough and evidence checklist:** [Employer demonstration](docs/EMPLOYER-DEMO.md). This is an educational demonstration, not a production deployment; manually reproduce the outcomes before claiming independent implementation.

**Start here:** [Technical case study](docs/CASE-STUDY.md) · [Cloud verification](docs/VALIDATION.md) · [Reproducible demonstration](docs/DEMO-EVIDENCE.md)

**Type:** Newly built educational physics/programming demo. **Not** Alexander's original academic capstone and must not be represented as such.

## Objective
Simulate the vertical flight of a simplified model rocket using small time steps, produce telemetry CSV, and render a standalone SVG altitude chart. Demonstrates Python, numerical modeling, data export, visualization, and unit testing.

## Assumptions and limits

- One-dimensional vertical flight over flat ground
- Constant gravitational acceleration, constant thrust during motor burn
- Fixed initial mass (no changing propellant mass)
- Quadratic air drag in a fixed-density atmosphere
- Explicit Euler integration; illustrative, **not** flight-certified or suitable for actual vehicle engineering

## Run

```bash
python simulate.py --output telemetry.csv --chart altitude.svg
python simulate.py --thrust 55 --mass 1.5 --burn 2.5 --output telemetry-high-thrust.csv --chart high-thrust.svg
python -m unittest discover -s tests -v
python compare_flights.py --summary scenario-summary.csv --chart scenario-comparison.svg
```

The comparison script runs baseline, **15% higher thrust**, and **50% higher drag** scenarios, then exports a multi-series SVG and summary CSV with peak altitude, peak speed, and flight time. Its five additional tests assert physical directionality (higher thrust raises apogee and higher drag reduces it) plus output integrity. The simulator now rejects non-finite parameters and configurations exceeding one million integration steps. Twelve Python tests cover the simulator and comparison.

**Validation caveat:** These results establish internal consistency of a deliberately simplified numerical model. They do not validate it against measured flight data, nor demonstrate a physically certified model.

Open `altitude.svg` in a browser and inspect `telemetry.csv` in a spreadsheet. The program prints flight duration, estimated apogee, and maximum velocity.

## Engineering discussion

The program integrates acceleration into velocity and altitude, stops at ground impact, and records each sample. It separates data generation from export and includes physics sanity checks. Enhancements include variable mass, staging, wind, parameter sweeps, or a graphical control panel.

## Architecture

```mermaid
flowchart LR
  A[Flight parameters] --> B[Forces and acceleration]
  B --> C[Euler integration]
  C --> D[Telemetry samples]
  D --> E[CSV and SVG]
```

## Reproducible simulated result

Default settings produce an approximate **156 m apogee** and **12.7-second flight** in this simplified model. These are numerical simulation outputs, **not measurements from a physical launch**. Use CLI parameters to test how thrust, mass, motor burn, and timestep alter the estimate.

## Evidence checklist

- [ ] Run simulator and save generated CSV/chart screenshots
- [ ] Explain timestep accuracy and limitations of Euler integration
- [ ] Modify a physical parameter and compare apogee
- [ ] Document original contributions and commit them

## Resume use

Describe this as a **personal simulation project** only after Alexander has personally run, understood, and extended it. His original school rocket capstone should be documented separately if original evidence becomes available.
