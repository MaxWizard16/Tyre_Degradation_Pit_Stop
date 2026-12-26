# Formula 1 Tyre Degradation & Pit Stop Strategy Analysis

A Python-based motorsport analytics project investigating
the relationship between tyre age, tyre compound and lap
time to estimate tyre degradation and evaluate pit stop
strategies.

## Objective

The project aims to answer three key questions:

- How much lap time does each tyre compound lose per lap
  of tyre age?
- How confident can we be in these degradation estimates?
- How can these estimates inform pit stop timing and
  race strategy?

## Data Source

Historical Formula 1 race data is collected using the
[OpenF1 API](https://openf1.org/).

The initial development and validation dataset is based
on the 2025 Abu Dhabi Grand Prix at Yas Marina Circuit.

| Dataset Information | Value |
|---|---|
| Session Key | 9839 |
| Drivers | 20 |
| Lap Records | 1,156 |
| Tyre Stints | 47 |
| Master Dataset Features | 22 |
| Duplicate Lap Records | 0 |
| Missing Tyre Ages | 0 |

## Current Implementation

### 1. Data Acquisition

- Retrieve race session information using the OpenF1 API.
- Extract driver-wise lap times and sector timings.
- Retrieve tyre stint information and compound data.
- Perform initial data integrity checks.

### 2. Data Integration

- Merge lap and stint datasets using session and driver
  identifiers.
- Match individual laps to their corresponding stint
  using stint boundaries.
- Validate the merged dataset for missing and duplicate
  lap records.
- Assign tyre compounds and stint information to each lap.

### 3. Feature Engineering

Calculate tyre age while accounting for previously
used tyre sets:

Tyre Age = Initial Tyre Age + Current Lap - Stint Start Lap + 1

Tyre age represents the estimated accumulated age at
the end of each lap.

### 4. Data Validation

- Successfully matched all 1,156 original lap records.
- No duplicate lap records after integration.
- No missing tyre compounds.
- No missing or invalid calculated tyre ages.
- Validated tyre-age transitions across pit stops.

## Repository Structure

    Tyre_Degradation_Pit_Stop/
    ├── 1st.py
    ├── abu_dhabi_2025_laps.csv
    ├── abu_dhabi_2025_master.csv
    └── README.md

## Project Roadmap

- [x] OpenF1 API integration
- [x] Race lap data acquisition
- [x] Tyre stint data acquisition
- [x] Lap and stint integration
- [x] Tyre-age feature engineering
- [x] Dataset validation
- [ ] Comprehensive race data cleaning
- [ ] Exploratory data analysis and visualization
- [ ] Fuel-load and race progression considerations
- [ ] Linear tyre degradation modelling
- [ ] Robust regression and model comparison
- [ ] Confidence intervals and uncertainty estimation
- [ ] Pit stop strategy simulation
- [ ] Multi-circuit validation
- [ ] Generalized race analysis pipeline
- [ ] Testing and reproducibility

## Technologies

- Python
- Pandas
- Requests
- OpenF1 API

Planned additions:

- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- SciPy

## Installation and Usage

Clone the repository:

    git clone https://github.com/MaxWizard16/Tyre_Degradation_Pit_Stop.git

Navigate to the project directory:

    cd Tyre_Degradation_Pit_Stop

Install the current dependencies:

    pip install pandas requests

Run the script:

    python 1st.py

## Limitations

Lap-time changes cannot be attributed exclusively to
tyre degradation. Other contributing factors include:

- Fuel consumption
- Track evolution
- Traffic and dirty air
- Driver pace management
- Weather and track temperature
- Safety Car and Virtual Safety Car periods
- Differences in car performance

The current implementation is a single-race prototype.
Degradation estimates and pit strategy recommendations
have not yet been implemented or validated.

The project will progressively expand to multiple
circuits to evaluate the reliability and generalizability
of the methodology.

## Project Status

In active development — data acquisition, integration,
feature engineering and initial validation are complete.

## Author

Tanish Bansal

B.E. Robotics and Artificial Intelligence
Thapar Institute of Engineering and Technology

Interests: Motorsport Analytics, Machine Learning,
Race Strategy and Robotics.