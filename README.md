# Sensor Data Quality Pipeline

Measuring data from sensors and test equipment is often noisy, while containing spikes, gaps and inconsistent values can make analysis unreliable. This project simulates that kind of data that builds a pipeline to detect and report quality issues automatically.

## What does it do? 
- Generates simulated sensor measurements with known spikes and missing values
- Detects outliers (z-score) and missing values
- Separates clean and flagged data
- Produces a data quality report

## Stack
Python, pandas & NumPy
