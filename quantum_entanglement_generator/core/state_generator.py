from typing import List, Dict, Any
import numpy as np
from quantum_entanglement_generator.utils.matrix_operations import (normalize_density_matrix, apply_noise_to_density_matrix)

class StateGenerator:
    def __init__(self):
        pass

    def generate_bell_state(self, state_type: str = 'psi_plus', noise_level: float = 0.0) -> np.ndarray:
        """Generates a Bell state density matrix.

        Args:
            state_type: The type of Bell state ('psi_plus', 'psi_minus', 'phi_plus', 'phi_minus').
            noise_level: The level of depolarizing noise to apply (0.0 to 1.0).

        Returns:
            A numpy array representing the density matrix.
        """
        if state_type == 'psi_plus':
            state_vector = np.array([1, 0, 0, 1]) / np.sqrt(2)
        elif state_type == 'psi_minus':
            state_vector = np.array([1, 0, 0, -1]) / np.sqrt(2)
        elif state_type == 'phi_plus':
            state_vector = np.array([1, 0, 0, 1]) / np.sqrt(2) # Note: For 2 qubits, this is same as psi_plus
            # For a more general representation, one might consider different basis expansions
            # but for standard Bell states, the vector is sufficient.
        elif state_type == 'phi_minus':
            state_vector = np.array([1, 0, 0, -1]) / np.sqrt(2) # Note: For 2 qubits, this is same as psi_minus
        else:
            raise ValueError("Invalid Bell state type. Choose from 'psi_plus', 'psi_minus', 'phi_plus', 'phi_minus'.")

        density_matrix = np.outer(state_vector, np.conj(state_vector))
        noisy_density_matrix = apply_noise_to_density_matrix(density_matrix, noise_level)
        return normalize_density_matrix(noisy_density_matrix)

    def generate_ghz_state(self, num_qubits: int = 3, noise_level: float = 0.0) -> np.ndarray:
        """Generates a GHZ state density matrix for n qubits.

        Args:
            num_qubits: The number of qubits in the GHZ state.
            noise_level: The level of depolarizing noise to apply (0.0 to 1.0).

        Returns:
            A numpy array representing the density matrix.
        """
        if num_qubits < 2:
            raise ValueError("GHZ state requires at least 2 qubits.")

        dim = 2**num_qubits
        state_vector = np.zeros(dim, dtype=complex)
        state_vector[0] = 1.0  # Corresponds to |00...0>
        state_vector[dim - 1] = 1.0  # Corresponds to |11...1>
        state_vector /= np.sqrt(2)

        density_matrix = np.outer(state_vector, np.conj(state_vector))
        noisy_density_matrix = apply_noise_to_density_matrix(density_matrix, noise_level)
        return normalize_density_matrix(noisy_density_matrix)

    def generate_dataset(self, num_samples: int, state_type: str = 'bell', **kwargs) -> List[Dict[str, Any]]:
        """Generates a dataset of entangled states.

        Args:
            num_samples: The number of samples to generate.
            state_type: The type of state to generate ('bell' or 'ghz').
            **kwargs: Additional arguments for state generation (e.g., num_qubits for GHZ, bell_state_type for Bell).

        Returns:
            A list of dictionaries, where each dictionary contains the state properties and its density matrix.
        """
        dataset = []
        for _ in range(num_samples):
            noise_level = np.random.rand() * kwargs.get('max_noise', 0.2) # Random noise up to max_noise
            state_properties = {
                'state_type': state_type,
                'noise_level': noise_level
            }
            density_matrix = None

            if state_type == 'bell':
                bell_type = kwargs.get('bell_state_type', 'psi_plus')
                state_properties['bell_state_type'] = bell_type
                density_matrix = self.generate_bell_state(state_type=bell_type, noise_level=noise_level)
            elif state_type == 'ghz':
                num_qubits = kwargs.get('num_qubits', 3)
                state_properties['num_qubits'] = num_qubits
                density_matrix = self.generate_ghz_state(num_qubits=num_qubits, noise_level=noise_level)
            else:
                raise ValueError("Unsupported state type. Choose from 'bell' or 'ghz'.")

            if density_matrix is not None:
                state_properties['density_matrix'] = density_matrix.tolist() # Convert numpy array to list for JSON serialization
                dataset.append(state_properties)

        return dataset
