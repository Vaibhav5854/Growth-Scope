# GrowthLens | Growth and unit economics for a marketplace

**Lab 1 · Where did the growth come from?**  
Vaibhav Raj · BIT Mesra · Independent learning project

A marketplace can grow by bringing in buyers, encouraging repeat purchases or raising basket value. Start with a point you can verify. How much of the increase in merchandise sales came from people who had already bought in an earlier month?

## Start on Windows

1. Extract the ZIP fully. In VS Code open the **GrowthLens_Lab** folder containing this file. The folder already contains the nine Olist CSVs.
2. Read **docs/business_problem.md** and write your prediction.
3. Open a PowerShell terminal in the project folder. Use Python 3.10 or newer and run the following. If the Python launcher is unavailable, substitute `python` for `py`.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

4. Open **notebooks/01_growth_baseline.ipynb** using the Python and Jupyter extensions in VS Code. Select the kernel from **.venv**. Run a cell, explain its result, then move to the next one. Complete the self-check at the bottom.
5. If you prefer the terminal, the same seven worked steps are in **start.py**. The notebook includes extra exercises.

```powershell
.\.venv\Scripts\python.exe start.py
```

6. Inspect **results/monthly_growth.csv** and **results/first_half.csv**. The included summaries let you check your run. Python also creates **results/orders_for_sql.csv**. This larger file is generated locally. The MySQL exercise in **sql/** is optional for this lesson.
7. Write a three-sentence finding in **docs/my_decision.md**. State the numbers, the interpretation and one evidence gap. Compare with **docs/checkpoints.md** only after trying the exercise.

## Data and reproducibility

The nine CSVs in **data/raw/** are unmodified files from the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), © Olist. This educational adaptation retains [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Changes include a filtered reporting window, joined order totals, new buyer-month labels and summary reports. No affiliation with Olist. The historical data describe Brazil. Do not infer current Indian market economics.

For a public portfolio, leave raw and order-level data out of Git, retain source attribution, and give readers the Kaggle link. The notebook uses the four original order, customer, item and payment filenames. Reviews, products, sellers, geolocation and translation are available for later lessons.

This folder starts the broader project. It does not overwrite the earlier delivery case. Today's numbers use observed records only. No spend, experiments or profits are simulated here.
