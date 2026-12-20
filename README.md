# London Fire Brigade response times: analysis and prediction of first-pump arrival

![Tests](https://github.com/edsanzd/london-fire-response/actions/workflows/tests.yml/badge.svg)

Analysis of 1.18 million London Fire Brigade incidents from 2015 to 2025: what drives the time the first fire engine takes to arrive, and how well it can be predicted once that engine is mobilised. Built on open data from the London Datastore.

## Key results
- The median first-pump attendance time is **4.98 minutes**; 90% of incidents are reached within **7.97 minutes**.
- **Location matters most.** The median ranges from 4.22 minutes in Kensington and Chelsea to 5.98 in Hillingdon, with inner boroughs faster than outer ones.
- **Travel makes up 77% of the attendance time**, turnout (leaving the station) 23%. Night calls are slower because of turnout; midday calls because of travel.
- A **gradient boosting model** predicts the attendance time with a mean absolute error of **1.17 minutes** on unseen years (2024–2025), against 1.61 minutes for the median of each first-pump station.

## Questions
1. **Trend:** how did the first-pump attendance time change between 2015 and 2025, including the COVID period?
2. **Where and when:** in which boroughs, hours and weekdays is it longer?
3. **Turnout vs travel:** how much of the total time is spent leaving the station, and how much travelling?
4. **Prediction:** can the attendance time be predicted once the first pump is mobilised, and does a model beat a simple baseline?

## Results

### 1. Trend
The yearly median fell from 5.15 minutes in 2015 to 4.75 in 2020 and rose again to 5.15 in 2025. The 90th percentile follows the same shape (8.40, 7.40, 8.25 minutes).

![Monthly attendance time](reports/figures/attendance_evolution.png)

### 2. Where and when
Outer boroughs (Hillingdon, Bromley, Enfield, Havering) are the slowest. By hour, the median is around 5.2 minutes at night (2:00–6:00) and in the middle of the day (11:00–17:00), and around 4.7 minutes around 9:00 and 20:00–23:00. The weekday changes it by about 11 seconds.

![Attendance time by borough](reports/figures/attendance_by_borough.png)

### 3. Turnout vs travel
Differences between boroughs and years come mainly from travel. At night, turnout rises to about 1.7 minutes, against about 1.05 during the day; in the middle of the day, travel rises to about 4.1 minutes.

![Turnout and travel time](reports/figures/turnout_travel.png)

A delay reason is recorded only for arrivals of 6 minutes or more (29.5% of incidents). It is recorded after arrival, so it is not used to predict.

### 4. Prediction
Models are trained on 2015–2022, compared on 2023 and evaluated once on 2024–2025. The error is the mean absolute error (MAE) in minutes.

| Model | Validation MAE (2023) | Test MAE (2024–2025) |
|---|---|---|
| Global median | 1.614 | |
| Median by first-pump station | 1.571 | 1.613 |
| Ridge regression | 1.537 | |
| Random Forest | 1.148 | |
| **Gradient boosting** | **1.132** | **1.174** |

Tree models clearly beat the linear one, which suggests that the combination of station and incident location matters more than either alone. According to SHAP, location features move the prediction most, followed by the hour of the call.

![Feature importance](reports/figures/feature_importance.png)

## Data
**Source:** London Datastore, London Fire Brigade.
- [Incident records](https://data.london.gov.uk/dataset/london-fire-brigade-incident-records)
- [Mobilisation records](https://data.london.gov.uk/dataset/london-fire-brigade-mobilisation-records)

**Period:** 1 January 2015 to 31 December 2025. The downloaded files include data up to October 2026, which is dropped to work with complete years only.

**Raw data** is not included in this repository; it is downloaded from the official source.

**Licence:** [Open Government Licence v2.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/2/). Contains public sector information licensed under the Open Government Licence v2.0.

This is an independent project with no official link to the London Fire Brigade.

## Approach
| Notebook | What it does |
|---|---|
| `lfb_01_data_audit` | Checks columns, rows, missing values, date formats and join keys of the six raw files, and converts them to Parquet. |
| `lfb_02_cleaning` | Keeps 2015–2025, parses dates, converts mobilisation times from GMT to London time, joins each incident with its first pump and saves clean tables. |
| `lfb_03_eda` | Answers questions 1–3. |
| `lfb_04_modelling` | Answers question 4: baselines, Ridge, Random Forest and gradient boosting with a temporal split, and SHAP interpretation. |

**Method decisions**
- Incidents without a first-pump attendance time (73,832) are excluded, not imputed.
- Coordinates are not imputed: the rounded ones are always present. According to the LFB metadata, exact coordinates are hidden for dwellings for privacy.
- The text "NULL" in the raw files is treated as a missing value.
- The model uses only information known when the first pump is mobilised; the incident's final classification, turnout, travel and delay reason are excluded.
- Incidents and mobilisations are joined by incident number (without the ".00" suffix of the older files) and year.

## Limitations
- The prediction is made once the first pump is mobilised, so it cannot be used to choose which station to send.
- The property category is assumed to be known at mobilisation; this has not been verified.
- Attendance times are observed only up to 20 minutes.
- Model parameters were not tuned. The Random Forest was trained on a sample of 200,000 incidents, and SHAP was computed on 500 validation incidents.

## Project structure
```
.
├── .github/workflows/  # CI: runs the tests on every push
├── data/
│   ├── raw/            # original files (not in the repository)
│   └── processed/      # Parquet copies and clean tables (not in the repository)
├── notebooks/          # analysis, numbered in run order
├── reports/figures/    # figures used in this README
├── src/lfb/            # project package: shared helpers
├── tests/              # automated tests
├── LICENSE             # MIT licence for the code
├── pyproject.toml      # makes lfb installable with pip
├── README.md
└── requirements.txt    # pinned library versions
```

## How to reproduce
1. Clone the repository and enter the folder.
2. Create and activate a virtual environment with Python 3.10:
   `python3 -m venv .venv` and `source .venv/bin/activate`
3. Install the dependencies and the project package:
   `pip install -r requirements.txt` and `pip install -e .`
4. Download the six raw files (three of incidents, three of mobilisations) from the London Datastore and save them, without renaming, in `data/raw/`.
5. Run the notebooks in order, from `lfb_01` to `lfb_04`. The first run of `lfb_01` converts the raw files to Parquet, which takes 30–60 minutes because the Excel files are slow to read. The SHAP step in `lfb_04` takes about 7 minutes.

The project was run with 3.7 GB of RAM; data is read by columns or in batches to stay within that limit.

## Tests
```
pytest
```
The tests also run on GitHub Actions on every push to `main`.

## Future work
- **Road distance:** add the road distance or driving time from the first pump's station to the incident. Location is the strongest factor, and the model now learns it only indirectly from station and coordinates.
- **Tuning:** tune the model parameters with a rolling yearly validation instead of a single validation year.
- **High percentiles:** predict a high percentile of the attendance time (for example the 90th), which is more useful for planning than a typical value.
- **Yearly update:** turn the notebooks into a pipeline that adds each new complete year, retrains the model and reports whether its error changes.

## Licence
The code is released under the [MIT Licence](LICENSE). The data is licensed separately under the Open Government Licence v2.0 (see [Data](#data)).

## Author
Eduardo Sánchez-Durán