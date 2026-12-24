'''Contains functions for displaying charts and graphs'''
from dataclasses import dataclass

import matplotlib.pyplot as plt
import pandas as pd


@dataclass
class GraphTexts:
    '''
    Common texts for graphs

    title: The title of the graph

    x_label: The label of the x axis

    y_label: The label of the y axis
    '''

    title: str = ""
    x_label: str = ""
    y_label: str = ""


def present_barchart(
    x: pd.Series,
    y: pd.Series,
    texts: GraphTexts,
    xlabel_rot: float = 0.
):
    '''Presents a bar chart'''
    _, ax = plt.subplots()
    ax.bar(x, y)
    ax.grid(True, axis='y', zorder=0)
    ax.set_title(texts.title)
    ax.set_xlabel(texts.x_label)
    ax.set_ylabel(texts.y_label)
    if xlabel_rot > 0.:
        plt.xticks(rotation = xlabel_rot, ha="right")
    plt.tight_layout()
    plt.show()


def present_linegraph(
    x: pd.Series,
    y: pd.Series,
    texts: GraphTexts
):
    '''Presents a line graph'''
    _, ax = plt.subplots(figsize=[9,6])
    ax.plot(x, y)
    ax.set_title(texts.title)
    ax.set_xlabel(texts.x_label)
    ax.set_ylabel(texts.y_label)
    ax.grid()
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()
