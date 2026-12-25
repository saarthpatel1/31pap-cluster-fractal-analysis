import csv
import os
from typing import List, Tuple, Dict
import numpy as np


def load_particle_positions(filename: str, directory: str) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    From a CSV file load particle positions and cluster IDs.

    The parameters used:
    filename (str): Name of file with particle positions.
    directory (str): Directory in which it is located.

    This returns:
    Tuple[np.ndarray, np.ndarray, np.ndarray]:
        The x coordinates of particles
        The y coordinates of particles
        The cluster numbers associated with the particles.
    """
    file_path = os.path.join(directory, filename)
    x_coords = []
    y_coords = []
    cluster_numbers = []
    with open(file_path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            x_coords.append(float(row['x']))
            y_coords.append(float(row['y']))
            cluster_numbers.append(int(row['cluster']))
    return np.array(x_coords), np.array(y_coords), np.array(cluster_numbers)


if __name__ == '__main__':
    x_coord, y_coord, cluster_number = load_particle_positions('COM_tracking_33.55C.csv', 'data')
    print(f"Loaded file with cluster labels ranging from {min(cluster_number)} to {max(cluster_number)}")
