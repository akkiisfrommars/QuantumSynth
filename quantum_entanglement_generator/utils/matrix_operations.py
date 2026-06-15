import numpy as np

def normalize_density_matrix(density_matrix: np.ndarray) -> np.ndarray:
    """Normalizes a density matrix so its trace is 1.

    Args:
        density_matrix: The input density matrix.

    Returns:
        The normalized density matrix.
    """
    trace = np.trace(density_matrix)
    if trace == 0:
        return density_matrix # Avoid division by zero if matrix is all zeros
    return density_matrix / trace

def apply_noise_to_density_matrix(density_matrix: np.ndarray, noise_level: float) -> np.ndarray:
    """Applies depolarizing noise to a density matrix.

    Args:
        density_matrix: The input density matrix.
        noise_level: The level of depolarizing noise (0.0 to 1.0).

    Returns:
        The density matrix with noise applied.
    """
    if not (0.0 <= noise_level <= 1.0):
        raise ValueError("Noise level must be between 0.0 and 1.0.")

    dim = density_matrix.shape[0]
    identity_matrix = np.eye(dim)
    noisy_density_matrix = (1 - noise_level) * density_matrix + (noise_level / (dim - 1)) * (identity_matrix - density_matrix)
    return noisy_density_matrix
