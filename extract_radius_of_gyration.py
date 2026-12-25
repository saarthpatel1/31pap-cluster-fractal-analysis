import numpy as np
import read_data
from typing import Tuple, List, Dict, Any


def calculate_Rg(particle_positions: np.ndarray) -> float:
    """
    Calculate the radius of gyration for a cluster of particles.

    The parameters are:
    particle_positions (np.ndarray): An array representing the particles x and y coordinates.

    This returns:
    float: The calculated radius of the gyration
    """
    center_of_mass = np.mean(particle_positions, axis=0)
    squared_distances = np.sum((particle_positions - center_of_mass)**2, axis=1)
    Rg = np.sqrt(np.mean(squared_distances))
    return Rg


def calculate_Rg_all_clusters(
    x_coords: np.ndarray,
    y_coords: np.ndarray,
    cluster_ids: np.ndarray
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Determine each cluster's radius of gyration using the particle positions.

    Parameters:
    x_coords (np.ndarray): Array for x-coordinates of particles.
    y_coords (np.ndarray): Array for y-coordinates of particles.
    cluster_ids (np.ndarray): Cluster IDs in an array for every particle.

    Returns:
    Tuple[np.ndarray, np.ndarray]:
        - Cluster sizes are an array of the number of particles in each cluster.
        - Each cluster's array of radii of gyration.
    """
    particle_positions = np.column_stack((x_coords, y_coords))
    unique_clusters = np.unique(cluster_ids)
    cluster_sizes = []
    radii_of_gyration = []
    for cluster in unique_clusters:
        cluster_positions = particle_positions[cluster_ids == cluster]
        cluster_sizes.append(len(cluster_positions))
        radii_of_gyration.append(calculate_Rg(cluster_positions))
    return np.array(cluster_sizes), np.array(radii_of_gyration)


if __name__ == "__main__":
    # Task 2.2: calculate radius of gyration for center-of-mass positions
    x_coord, y_coord, cluster_id = read_data.load_particle_positions(
        'COM_tracking_33.55C.csv',
        'data'
    )
    cluster_size, Rg = calculate_Rg_all_clusters(x_coord, y_coord, cluster_id)
