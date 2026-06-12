"""Module for visualising datasets using Bokeh."""

import numpy as np
from bokeh.layouts import gridplot
from bokeh.palettes import Viridis256
from bokeh.plotting import figure, show


class DataVisualiser:
    """Provides visualisation utilities for datasets."""

    def __init__(self):
        """Initialize the DataVisualiser."""
        pass

    def _get_y_cols_and_palette(self, df):
        """Define the color-palette for y-columns used for plotting.
        Args:
            df: pandas dataframe containing the data
        Returns:
            Tuple of (y_cols DataFrame, list of color strings from Viridis256 palette).
        """
        y_cols = df.loc[:, df.columns != "x"]
        n = len(y_cols.columns)
        step = max(1, len(Viridis256) // n)
        mypalette = [Viridis256[i * step] for i in range(n)]
        return y_cols, mypalette

    def scatter_plot_grid(self, df, num_cols):
        """Build a scatter plot for dataframe used for plotting.
        Args:
            df: pandas dataframe containing the data
            num_cols: number of columns to include in the grid plot
        """
        y_cols, mypalette = self._get_y_cols_and_palette(df)
        plots = []

        for i, y in enumerate(y_cols):
            p = figure(width=300, height=300, title=y)
            p.scatter(df["x"], df[y], color=mypalette[i], alpha=0.5, size=5)
            plots.append(p)

        grid = gridplot(plots, ncols=num_cols)
        show(grid)

    def histogram_plot_grid(self, df, num_cols):
        """Build a histogram plot for dataframe used for plotting.
        Args:
            df: pandas dataframe containing the data
            num_cols: number of columns to include in the grid plot
        """
        y_cols, mypalette = self._get_y_cols_and_palette(df)
        plots = []

        for i, y in enumerate(y_cols):
            p = figure(width=670, height=400, toolbar_location=None,
                       title=f"Distribution of {y}")
            bins = np.linspace(df[y].values.min(), df[y].values.max(), 40)
            hist, edges = np.histogram(df[y], density=True, bins=bins)
            p.quad(top=hist, bottom=0, left=edges[:-1], right=edges[1:],
                   fill_color=mypalette[i], line_color="white",
                   legend_label=y)

            p.y_range.start = 0
            p.xaxis.axis_label = "y distribution"
            p.yaxis.axis_label = "PDF(y)"

            plots.append(p)

        grid = gridplot(plots, ncols=num_cols)
        show(grid)

    def training_vs_ideal_plot(self, df_train, df_ideal, summary, num_cols):
        """Build a scatter and line plots for dataframes.
        Args:
            df_train: pandas dataframe containing the data for training functions
            df_ideal: pandas dataframe containing the data for ideal functions
            summary: pandas dataframe containing the names of selected ideal functions for training functions
            num_cols: number of columns to include in the grid plot
        """

        plots = []
        for _, row in summary.iterrows():
            train_col = row["training_function"]
            ideal_col = row["ideal_function"]

            p = figure(width=600, height=600, toolbar_location=None,
                       title=f"{train_col} training vs {ideal_col} ideal")
            p.scatter(df_train["x"], df_train[train_col],
                      color="tomato", size=5, alpha=0.7, legend_label=train_col)
            p.line(df_ideal["x"], df_ideal[ideal_col],
                       color="navy",line_width=2, legend_label=ideal_col)
            p.legend.location = "top_left"
            plots.append(p)

        grid = gridplot(plots, ncols=num_cols)
        show(grid)

    def test_vs_ideal_plot(self, df, results):
        """Build a scatter plot for test data showing mapped and unmapped points.
        Args:
            df: pandas dataframe containing the test data (x, y)
            results: pandas dataframe containing mapped ideal functions and Delta Y
        """
        merged = df.merge(results, on=["x", "y"], how="left")

        color_map = {"y13": "tomato", "y24": "navy", "y36": "green", "y40": "orange"}
        merged["sz"] = merged["Delta Y"].fillna(0) * 30 + 5

        p = figure(width=700, height=500, title="Test data mapped vs unmapped points sized by Delta Y")

        unmapped = merged[merged["No. of ideal func"].isna()]
        p.scatter(unmapped["x"], unmapped["y"], color="grey",
                  size=5, alpha=0.5, legend_label="unmapped")

        for func, color in color_map.items():
            subset = merged[merged["No. of ideal func"] == func]
            if not subset.empty:
                p.scatter(subset["x"], subset["y"], color=color,
                          size=subset["sz"], alpha=0.7, legend_label=func)

        p.legend.location = "top_left"
        show(p)