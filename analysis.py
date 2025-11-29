# marimo notebook

# Your email as a comment
# Contact: 24f1002320@ds.study.iitm.ac.in

import marimo
import numpy as np
import pandas as pd
import plotly.express as px

app = marimo.App()

# --- Cell 1: Data generation ---
# Generates synthetic data; used by later cells.
@app.cell
def cell1():
    np.random.seed(42)
    x = np.linspace(0, 10, 200)
    y = 3 * x + np.random.normal(0, 5, size=len(x))
    data = pd.DataFrame({"x": x, "y": y})
    # Documenting flow: data is passed to visualization cells
    return data

# --- Cell 2: Slider widget for selecting smoothing level ---
@app.cell
def cell2(marimo):
    smoothing = marimo.ui.slider(0, 20, 1, label="Smoothing Strength")
    # Flow: 'smoothing' influences the markdown and plot cells
    smoothing
    return smoothing

# --- Cell 3: Dynamic markdown depending on slider ---
@app.cell
def cell3(smoothing):
    message = f"### Current smoothing level: **{smoothing.value}**\nHigher values apply stronger moving average smoothing."
    message
    return message

# --- Cell 4: Visualization with smoothing applied ---
@app.cell
def cell4(data, smoothing, px):
    window = max(1, smoothing.value)
    data_smoothed = data.copy()
    data_smoothed["smooth_y"] = data["y"].rolling(window).mean().fillna(method="bfill")

    fig = px.line(data_smoothed, x="x", y="smooth_y", title="Smoothed Relationship Between X and Y")
    fig
    return fig

app.run()
