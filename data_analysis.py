import numpy as np
import scipy
from typing import List, Tuple


def linear_model(x, a, b):
    return a + b*x


def fit_power_law(cluster_size: np.ndarray, radius_gyration: np.ndarray) -> Tuple[float, float, float, float]:
    """
    Rg = A * N^(1/D) is the power relationship that fits the data.

    The parameters:
    cluster_size: An array of cluster sizes (N) (np.ndarray).
    Array of radii of gyration (Rg) is called radius_gyration (np.ndarray).

    This returns:
     A tuple with 4 variables (float)
        - A (float): The power-law's pre-factor
        - stdA (float): Standard deviation of A.
        - D (float): The inverse of the power-law exponent, or fractal dimension.
        - stdD (float): Standard deviation of D.
    """
    log_N = np.log10(cluster_size)
    log_Rg = np.log10(radius_gyration)
    param, cov = scipy.optimize.curve_fit(linear_model, log_N, log_Rg)
    A = 10**param[0]
    D = 1/param[1]
    error = np.sqrt(np.diag(cov))
    stdA = A * error[0]
    stdD = error[1] / param[1]**2
    return (A, D, stdA, stdD)


if __name__ == '__main__':
    # Example of a fit for y = x
    a, D, stda, stdD = fit_power_law(np.array([1, 2, 3, 4]), np.array([1, 2, 3, 4]))
    print(f"{a} += {stda}")
    print(f"{D} += {stdD}")
