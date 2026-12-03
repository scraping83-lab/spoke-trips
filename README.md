# spoke-trips

Daily trip analysis for the Spoke bike-share network. `notebooks/trips.ipynb` is a parameterized notebook (data path, minimum trip count) executed with papermill; `scripts/validate.py` checks the dataset schema first. The Notebooks workflow runs both on every push and pull request, attaches the executed notebook, chart and metrics as an artifact, and prints the metrics in the run summary.

```bash
pip install -r requirements.txt
python scripts/validate.py data/trips.csv
papermill notebooks/trips.ipynb output/trips.ipynb -p data_path data/trips.csv -p min_trips 100
```
