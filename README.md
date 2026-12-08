# Hotel Booking Demand Analysis – EDA

**Course:** CSB314 – Exploratory Data Analysis (CA04)  
**Domain:** Hospitality and Business Analytics  
**Primary artifact:** `notebooks/Hotel_Booking_EDA.ipynb`

## Project objective
Explore historical City Hotel and Resort Hotel booking records to understand booking volume, cancellation patterns, seasonality, lead time, stay duration, customer segments and Average Daily Rate (ADR). This is a descriptive EDA project, not a predictive model.

## Dataset
The raw `dataset/hotel_bookings.csv` file is not tracked in this repository. Download it from the source page below and place it in `dataset/` before running the notebook. The notebook keeps the raw file unchanged and works on separate DataFrame copies. It removes exact duplicate rows from the working analysis copy, reporting the row counts before and after; this is a documented analytical choice because the source does not provide a unique booking identifier.

Original dataset source: https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand

Review the current Kaggle page, licence and dataset terms before redistribution or reuse. The source link is included for attribution.

## Setup

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m ipykernel install --user --name hotel-booking-eda --display-name "Python (Hotel Booking EDA)"
```

## Run
Open the project root in VS Code. Open `notebooks/Hotel_Booking_EDA.ipynb`, select the `Python (Hotel Booking EDA)` kernel, and choose **Restart Kernel and Run All Cells**.

The notebook resolves the project root when launched from either the project folder or `notebooks/`. If the CSV is moved, put it back at `dataset/hotel_bookings.csv`.

## Project structure

```text
Hotel-Booking-EDA/
├── dataset/
│   └── DOWNLOAD_DATASET.md
├── notebooks/
│   └── Hotel_Booking_EDA.ipynb
├── src/
│   └── eda_utils.py
├── outputs/
│   ├── charts/
│   ├── interactive/
│   └── reports/
├── month_season_lookup.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## Integration table note
The Kaggle source provides one main booking CSV. `month_season_lookup.csv` is a student-created lookup table mapping arrival months to month numbers and seasons, used to demonstrate the CA04 relational integration tasks. It is not an additional original Kaggle source table.

## Important analytical cautions
- Keep the raw dataset unchanged; work on copies.
- Exact duplicates are identified and removed from the working analysis copy as required by the assignment. Because no unique booking identifier is present, identical rows are not automatically proof of a source-system error.
- Missing `children` values remain missing in the source working column; they are treated as zero only when deriving `total_guests` and family flags, and that assumption is documented.
- `estimated_booking_value` is an analytical proxy (ADR × total nights) for qualifying non-cancelled records; it is not verified realised revenue.
- Outliers are investigated rather than automatically deleted.
- Correlation and group differences are descriptive and do not establish causation.
- CLT and distribution-shape examples are explicitly labelled simulations; they are not presented as observed hotel records.

## Deliverables
- Executed and documented Jupyter Notebook
- Reusable helper functions (`src/eda_utils.py`)
- `requirements.txt`
- Student-created month-season lookup table
- Source CSV download instructions (the CSV itself is excluded from Git)
- Generated charts and interactive Plotly HTML files are created locally and excluded from Git
