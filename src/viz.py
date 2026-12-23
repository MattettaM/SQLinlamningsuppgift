'''Contains functions for displaying charts and graphs'''
import matplotlib.pyplot as plt
import pandas as pd


def present_barchart(
    x: pd.Series,
    y: pd.Series,
    title: str,
    xlabel: str,
    ylabel: str,
    xlabel_rot: float = 0.
):
    '''Presents a bar chart'''
    _, ax = plt.subplots()
    ax.bar(x, y)
    ax.grid(True, axis='y', zorder=0)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if xlabel_rot > 0.:
        plt.xticks(rotation = xlabel_rot, ha="right")
    plt.tight_layout()
    plt.show()

def present_linegraph(
    x: pd.Series,
    y: pd.Series,
    title: str,
    xlabel: str,
    ylabel: str
):
    '''Presents a line graph'''
    _, ax = plt.subplots(figsize=[9,6])
    ax.plot(x, y)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid()
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()
