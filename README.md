# Numpy-Pandas-Data-Cleaning
"My Cleaning Project" focuses on cleaning and merging three datasets: only_wood_customer_us_1.csv, only_wood_customer_us_2.csv, and only_wood_customer_us_3.csv. The project corrects inconsistencies in fields like Gender, Name, Age, Email, and City, standardizes formats, and addresses missing values. The cleaned datasets are merged into a single, structured dataset, ready for reliable analysis or use.

## Run locally

Requires Python 3.10 or newer. Clone the repository and install dependencies in a virtual environment:

```bash
git clone https://github.com/muhammadjon-merzaqulov/Numpy-Pandas-Data-Cleaning.git
cd Numpy-Pandas-Data-Cleaning
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python data_cleaning_project.py
```

On Windows, activate the environment with `.venv\\Scripts\\activate`.

The script loads the three `only_wood_customer_us_*.csv` files from its own directory, so it can also be invoked by an absolute path from a different working directory. It writes `data_ready.db` beside the script and replaces the generated `customers` table on each run. Keep unrelated data in a different database.

## Inputs and output

- `only_wood_customer_us_1.csv`: comma-separated customer data.
- `only_wood_customer_us_2.csv`: semicolon-separated customer data.
- `only_wood_customer_us_3.csv`: mixed tab/comma-separated customer data.
- `Data_Cleaning_Project.ipynb`: original exploratory notebook.
- `data_cleaning_project.py`: local script exported from that analysis.
- `data_ready.db`: generated SQLite database; not a source dataset.

The existing cleanup standardizes names, gender, email and city values, combines the frames, and drops rows with missing values. The original exploratory notebook may still contain Colab-specific paths; use the script for the local workflow above.

Inspect the generated table:

```sql
SELECT COUNT(*) FROM customers;
PRAGMA table_info(customers);
```

The cleaning rules are tailored to these source files. Validate them before applying the script to a different dataset.

## Verify local execution

```bash
python -m unittest discover -s tests -v
```

The regression check copies the bundled inputs into a temporary checkout, launches the script from a different directory, verifies 29,491 SQLite rows, and runs it again to check that the generated table is replaced rather than appended. It does not overwrite your local database.
