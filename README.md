# Weather ML Toolkit

Python tools for meteorological data and machine learning, built during my
Research & Development internship at the **National Center for Meteorology
(NCM)**, Saudi Arabia, June to August 2025.

They form one workflow: **collect** observations and reanalysis data, **derive**
indicators from it, **forecast** weather, and **apply** the forecast to
agriculture.

| Project | What it does | Stack |
|---|---|---|
| [`crop-yield-forecast/`](crop-yield-forecast/) | Two-stage pipeline: forecasts 366 days of daily weather from decades of history, then predicts per-crop yield under rain-fed and irrigated conditions. Run for Jeddah, Buraidah and Kolkata. | scikit-learn (Random Forest), pandas, matplotlib |
| [`ndvi-agriculture-map/`](ndvi-agriculture-map/) | Cloud-free 2024 NDVI composite of Saudi Arabia from Landsat 8, styled in QGIS to map agricultural land. | Google Earth Engine, QGIS |
| [`cds-climate-downloader/`](cds-climate-downloader/) | Downloads multi-year Copernicus CDS requests in yearly chunks (sequential or parallel) and merges them into one NetCDF file. | cdsapi, xarray, multiprocessing |
| [`uwyo-weather-scraper/`](uwyo-weather-scraper/) | Scrapes hourly surface observations from the University of Wyoming archive into Excel without column misalignment. | requests, BeautifulSoup, pandas |
| [`showalter-index/`](showalter-index/) | Batch-computes the Showalter Index (thunderstorm potential) for every row of an Excel sounding file. | MetPy, pandas |

Each folder has its own README with usage instructions.

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

`cds-climate-downloader` also needs a free Copernicus CDS account and API key;
its README covers that.

## Notes

- Trained models (`*.pkl`), generated forecasts and scraped workbooks are build
  outputs and are not committed. Each script recreates them.
- These projects were originally five separate repositories. They were
  combined here in December 2026 with their original dates kept.
