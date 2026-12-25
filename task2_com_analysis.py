import read_data
import extract_radius_of_gyration
import data_analysis
import matplotlib.pyplot as plt
import numpy as np
from typing import Tuple, List, Dict, Any
from matplotlib.axes import Axes
from matplotlib.figure import Figure


def plot_Rg_com_positions(cluster_size: np.ndarray, radius_gyration: np.ndarray) -> Tuple[Figure, Axes]:
    """
    We are plotting the radius of gyration as a function of the cluster size.
    The parameters used are:
    cluster_size (np.ndarray): An array featuring the cluster sizes.
    radius_gyration (np.ndarray): An array corresponding to the radii of gyration.

    This will return:
    Tuple[Figure, Axes]: The axes and figures used for the plot.
    """
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(cluster_size, radius_gyration, color='blue', label='Data points', marker='o')
    ax.set_xlabel("Number of Particles (N)", fontsize=11)
    ax.set_ylabel("Radius of Gyration (Rg) [um]", fontsize=11)
    ax.set_title("Radius of Gyration vs. Number of Particles", fontsize=12)
    ax.legend()
    return fig, ax


def plot_add_powerlaw_fit(A, D, fig, ax):
    """
    Gives the plot a power-law fit.

    The parameters are:
    A (float): The first fitted parameter, which represents the pre factor in the power-law equation.
    D (float): The second fitted parameter, which represents the power law exponents.
    fig (Figure): The Matplotlib figure object where the plot is drawn.
    ax (Axes): The Matplotlib axes object used to modify the plot.
    """
    x = np.linspace(1, 100, 500)
    y = A * (x ** (1/D))
    ax.plot(x, y, label=f"Power-law fit: A={A:.2f}, D={D:.2f}", color='red')
    ax.legend()
    return fig, ax


def execute_task_2() -> None:
    """
    Execute the entire procedure of task 2: load data, calculate the
    radius of gyration, plot the data and perform the fitting procedure.
    """
    x_coord, y_coord, cluster_number = read_data.load_particle_positions("COM_tracking_33.55C.csv", "data")
    cluster_size, radius_gyration = extract_radius_of_gyration.calculate_Rg_all_clusters(x_coord, y_coord, cluster_number)
    fig, ax = plot_Rg_com_positions(cluster_size, radius_gyration)
    ax.set_xscale('log')
    ax.set_yscale('log')
    A, D, stdA, stdD = data_analysis.fit_power_law(cluster_size, radius_gyration)
    print(f"{A} +- {stdA}")
    print(f"{D} +- {stdD}")
    fig, ax = plot_add_powerlaw_fit(A, D, fig, ax)
    fig.savefig("Figure_Task2.png")


if __name__ == "__main__":
    execute_task_2()
