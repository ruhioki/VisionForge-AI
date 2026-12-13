# CleanSight — Data Cleaning & Visualization Studio

A browser-based data cleaning and exploratory analysis tool built for the **Data Cleaning & Visualization Project** assignment.

## Features

- Import CSV files or load the included interactive demo dataset.
- Preview the dataset and inspect its row/column counts.
- Scan for missing values, exact duplicate rows, empty columns, and surrounding whitespace.
- Clean missing values by dropping affected rows or filling with numeric mean, median, zero, most-common value, or a custom value.
- Remove duplicate rows, trim whitespace, normalize text case, and convert selected columns to numeric values.
- Profile columns by inferred type, completeness, and distinct-value count.
- Generate bar, line, pie, scatter, and histogram visualizations.
- Inspect numeric descriptive statistics: count, mean, median, minimum, maximum, and range.
- Export the cleaned dataset to CSV and restore the original in-memory dataset.
- Responsive layout for desktop and mobile.

## Run it

This project is a static web app. Open `index.html` in a modern browser, or serve this folder with any static web server. Papa Parse and Chart.js are loaded from public CDNs, so an internet connection is needed for those libraries.

### Publish with GitHub Pages

A GitHub Actions workflow in `.github/workflows/deploy-cleansight-pages.yml` publishes this app folder to GitHub Pages. In repository **Settings → Pages**, select **GitHub Actions** as the build and deployment source. Push the workflow to the branch you want to publish and check the Actions tab for the deployment URL.

## Methodology

1. **Inspect:** assess the dataset dimensions, inferred column types, completeness, duplicate records, and whitespace.
2. **Clean:** choose explicit transformations and review the updated preview and quality scan.
3. **Explore:** visualize column relationships and review descriptive statistics.
4. **Export:** download the cleaned data as a new CSV file.

## Data privacy and limitations

All CSV parsing and cleaning operations run locally in the browser. Dataset contents are not sent to an application backend. The external JavaScript libraries are loaded from CDNs. Numeric type inference and outlier interpretation are intentionally simple heuristics; review transformations against the dataset's domain before using the results.

## Tech stack

- HTML, CSS, vanilla JavaScript
- [Papa Parse](https://www.papaparse.com/) for CSV parsing and export
- [Chart.js](https://www.chartjs.org/) for interactive visualizations
- GitHub Pages / GitHub Actions for static hosting

## Repository layout

```text
data-cleaning-visualization/
├── index.html
└── README.md
.github/
└── workflows/
    └── deploy-cleansight-pages.yml
```
