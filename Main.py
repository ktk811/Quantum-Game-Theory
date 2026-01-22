import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime.fake_provider import FakeManilaV2

# 1. Initialize the Noise Model
# Based on the ibmq_manila calibration used in the paper
backend = FakeManilaV2()
simulator = AerSimulator.from_backend(backend)

def get_pgg_circuit(n_players, theta_list):
    """
    Constructs the N-player Quantum Public Goods Game circuit.
    Uses a GHZ state for entanglement-based coordination.
    """
    qc = QuantumCircuit(n_players)
    
    # Entanglement Stage: Create GHZ state
    qc.h(0)
    for i in range(n_players - 1):
        qc.cx(i, i + 1)
    
    qc.barrier()
    
    # Strategy Stage: Apply individual player choices
    for i in range(n_players):
        qc.ry(theta_list[i], i)
    
    qc.measure_all()
    return qc

def calculate_payoffs(counts, n_players, m, cost=1):
    """
    Calculates payoffs for the Public Goods Game.
    m: pot multiplier
    """
    total_shots = sum(counts.values())
    avg_payoff = 0
    
    for bitstring, freq in counts.items():
        # 0 = Contribute, 1 = Defect
        contributors = bitstring.count('0')
        pot_share = (contributors * cost * m) / n_players
        avg_payoff += (pot_share * freq)
        
    return avg_payoff / total_shots

# Example Execution for N=4, m=2.0
n, m = 4, 2.0
thetas = [0] * n  # Cooperative strategy
circuit = get_pgg_circuit(n, thetas)
transpiled = transpile(circuit, simulator)
counts = simulator.run(transpiled, shots=1024).result().get_counts()

print(f"Experimental Payoff (N={n}, m={m}): {calculate_payoffs(counts, n, m)}")
