# QuantumEntanglementStateGenerator

Generates synthetic datasets of quantum entanglement states and their properties. This tool is designed for simulating quantum computations and exploring quantum mechanics by providing realistic, yet controllable, entangled state data.

## Features

*   Simulates Bell states and GHZ states.
*   Generates density matrices for entangled states.
*   Creates datasets with varying noise levels.

## Setup

Install the required dependencies using pip:

```bash
pip install -r requirements.txt
```

## Usage

Run the main script to generate datasets. For example, to generate 5 samples of Bell states and save them to `bell_dataset.json`:

```bash
python quantum_entanglement_generator/cli/main.py --num_samples 5 --state_type bell --output_file bell_dataset.json
```

## License

This project is licensed under the MIT License.
