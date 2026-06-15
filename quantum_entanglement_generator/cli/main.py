import argparse
import json
from quantum_entanglement_generator.core.state_generator import StateGenerator

def main():
    parser = argparse.ArgumentParser(description="Quantum Entanglement State Generator.")
    parser.add_argument('--num_samples', type=int, default=10, help='Number of samples to generate.')
    parser.add_argument('--state_type', type=str, default='bell', choices=['bell', 'ghz'], help='Type of quantum state to generate.')
    parser.add_argument('--output_file', type=str, default='dataset.json', help='Path to save the generated dataset.')
    parser.add_argument('--num_qubits', type=int, default=3, help='Number of qubits for GHZ state.')
    parser.add_argument('--bell_state_type', type=str, default='psi_plus', choices=['psi_plus', 'psi_minus', 'phi_plus', 'phi_minus'], help='Type of Bell state to generate.')
    parser.add_argument('--max_noise', type=float, default=0.2, help='Maximum noise level for random noise generation.')

    args = parser.parse_args()

    generator = StateGenerator()
    
    generation_kwargs = {}
    if args.state_type == 'ghz':
        generation_kwargs['num_qubits'] = args.num_qubits
    elif args.state_type == 'bell':
        generation_kwargs['bell_state_type'] = args.bell_state_type

    dataset = generator.generate_dataset(
        num_samples=args.num_samples,
        state_type=args.state_type,
        max_noise=args.max_noise,
        **generation_kwargs
    )

    with open(args.output_file, 'w') as f:
        json.dump(dataset, f, indent=4)

    print(f"Generated {len(dataset)} samples and saved to {args.output_file}")

if __name__ == "__main__":
    main()
