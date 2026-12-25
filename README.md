# Cluster radius of gyration and fractal-dimension analysis

Coursework from **31PAP Programming for Applied Physics (2024-2)** at TU/e, Assignment 2 (submitted December 2024). Pair work by Saarth Patel and Ufuk Halatoglu, originally submitted on TU/e GitLab and copied here in December 2026 with only light formatting changes.

## What the code does

- `read_data.py` loads particle positions and cluster IDs from a CSV file.
- `extract_radius_of_gyration.py` calculates the radius of gyration, Rg, for each cluster from its centre of mass.
- `data_analysis.py` fits the power law Rg = A * N^(1/D) in log-log space and estimates the uncertainties on A and the fractal dimension D.
- `task2_com_analysis.py` plots Rg against cluster size N on log-log axes and overlays the fitted power law.

## Notes

The course-provided data files, assignment brief, tests and template code are not republished here, so `task2_com_analysis.py` expects a `data/COM_tracking_33.55C.csv` file that is not included. Python with NumPy, SciPy and Matplotlib is required.
