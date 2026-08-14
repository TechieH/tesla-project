# Tesla Stock Analysis

A Python-based exploratory data analysis project using historical Tesla stock data from 2010–2020.

## Project Overview

This project analyzes Tesla stock-market data using **NumPy, Pandas, Matplotlib, and Seaborn**. It follows the 19 tasks provided in the Tesla Stock Analysis problem statement.

The dataset contains **7 columns** and **2,579 rows**.

## Dataset

The dataset contains these attributes:

- `Date`
- `Open`
- `High`
- `Low`
- `Close`
- `Adj Close`
- `Volume`

The original problem statement identifies the dataset as Tesla stock data through 2020 and lists Google Colab, NumPy, Pandas, and Matplotlib among the required tools. fileciteturn1file0

## Objectives

The project covers:

1. Loading the dataset and checking its dimensions
2. Viewing the first 5 and last 10 records
3. Checking data types
4. Finding minimum and maximum numerical values
5. Detecting missing values
6. Visualizing missing values
7. Calculating mean, standard deviation, and median
8. Creating a correlation heatmap
9. Converting `Date` to datetime
10. Filtering records where `High > 450`
11. Finding the top 10 records by `Close`
12. Finding the bottom 10 records by `Open`
13. Plotting `Date` vs `High`
14. Plotting `Date` vs `Low`
15. Filtering trading volume between 1,000,000 and 1,500,000
16. Creating a `Date` vs `Volume` bar plot
17. Finding records where `Open == Close`
18. Creating histograms for Open, High, Low, Close, and Volume
19. Creating scatter plots for Open vs Close, High vs Low, and Volume vs Adj Close

These tasks correspond to the supplied problem statement. fileciteturn1file0

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Google Colab / Jupyter Notebook

## Project Structure

```text
Tesla-Stock-Analysis/
│
├── TSLA.csv
├── tesla_stock_analysis_solution.py
└── README.md
```

## How to Run

### Google Colab

1. Open Google Colab.
2. Upload `TSLA.csv`.
3. Upload `tesla_stock_analysis_solution.py`, or copy its code into a notebook cell.
4. Run the program.

### Local Jupyter / Python

Install the required libraries:

```bash
pip install numpy pandas matplotlib seaborn
```

Keep `TSLA.csv` in the same folder as the Python solution file and run:

```bash
python tesla_stock_analysis_solution.py
```

## Analysis and Visualizations

The solution generates:

- Missing-value visualization
- Correlation heatmap
- Date vs High line plot
- Date vs Low line plot
- Date vs Volume bar plot
- Open, High, Low, Close, and Volume histograms
- Open vs Close scatter plot
- High vs Low scatter plot
- Volume vs Adj Close scatter plot

## Important Note

The `TSLA.csv` file should be kept in the same working directory as the Python program when running locally. In Google Colab, upload the CSV before executing the solution.

## Academic Reference

This implementation is based on the supplied **Tesla Stock Analysis Problem Statement**, which specifies 19 analysis and visualization tasks and the Tesla dataset attributes. fileciteturn1file0

## Author

**Atul Pachauri**

Computer Science and Design  
IMS Engineering College, Ghaziabad

---

If you find this project useful, consider giving the repository a ⭐.
