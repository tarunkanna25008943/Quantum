
from itertools import product

try:
    from qiskit import QuantumCircuit, transpile
    from qiskit_aer import AerSimulator

    QISKIT_AVAILABLE = True
except ImportError:
    QISKIT_AVAILABLE = False


def read_graph():
    """Read the number of nodes and weighted edges from the terminal."""
    while True:
        try:
            n = int(input("Enter number of nodes: ").strip())
            e = int(input("Enter number of connections: ").strip())
            if n < 1 or e < 0:
                raise ValueError
            break
        except ValueError:
            print("Please enter valid positive integers.")

    edges = []
    print("\nEnter each connection as: u v weight")
    print("Example: 0 1 1 or 0 1 (default weight = 1)")

    for i in range(e):
        while True:
            try:
                data = input(f"Connection {i + 1}: ").strip()
                parts = data.split()

                if len(parts) == 2:
                    u, v = map(int, parts)
                    weight = 1
                elif len(parts) == 3:
                    u, v, weight = map(float, parts[:3])
                    u = int(u)
                    v = int(v)
                else:
                    raise ValueError

                if not (0 <= u < n and 0 <= v < n):
                    raise ValueError
                if u == v:
                    raise ValueError
                if weight < 0:
                    raise ValueError
                edges.append((u, v, float(weight)))
                break
            except ValueError:
                print("Invalid edge. Use: u v or u v weight with valid node numbers and non-negative weights.")

    return n, edges


def cut_value_for_partition(bits, edges):
    """Return the cut value for a binary partition represented by bits (list/tuple of 0/1)."""
    value = 0.0
    for u, v, weight in edges:
        if bits[u] != bits[v]:
            value += weight
    return value


def enumerate_all_bitstrings(n, edges):
    """Print all binary assignments and their cut values."""
    results = []
    for assignment in range(1 << n):
        bits = [(assignment >> (n - 1 - i)) & 1 for i in range(n)]
        value = cut_value_for_partition(bits, edges)
        results.append((assignment, bits, value))

    print("\n========== ALL BINARY ASSIGNMENTS ==========")
    print("Binary -> Cut Value")
    for assignment, bits, value in results:
        bit_string = "".join(str(bit) for bit in bits)
        print(f"{bit_string} -> {value:.2f}")

    best_assignment = max(results, key=lambda item: item[2])
    best_bits = best_assignment[1]
    best_value = best_assignment[2]
    print("\nBest assignment:")
    print("Binary:", "".join(str(bit) for bit in best_bits))
    print("Cut value:", best_value)

    return results


def build_qaoa_circuit(n, edges, p=2, gamma=0.7, beta=0.5):
    """Construct a QAOA circuit for the max-cut problem."""
    qc = QuantumCircuit(n, n)

    # Initial superposition
    for i in range(n):
        qc.h(i)

    # QAOA layers
    for _ in range(p):
        # Cost Hamiltonian: sum_{(u,v)} w * (I - Z_u Z_v) / 2
        for u, v, weight in edges:
            qc.cx(u, v)
            qc.rz(2 * gamma * weight, v)
            qc.cx(u, v)

        # Mixer Hamiltonian: sum_{i} X_i
        for i in range(n):
            qc.rx(2 * beta, i)

    qc.measure(range(n), range(n))
    return qc


def run_qaoa(n, edges):
    """Execute a QAOA circuit and return the approximate probability distribution over bitstrings."""
    if not QISKIT_AVAILABLE:
        print("\nQiskit is not installed, so QAOA cannot be run in this environment.")
        return {}

    try:
        simulator = AerSimulator()
        circuit = build_qaoa_circuit(n, edges, p=2, gamma=0.7, beta=0.5)
        compiled = transpile(circuit, simulator)
        result = simulator.run(compiled, shots=8192).result()
        counts = result.get_counts()
    except Exception as exc:
        print(f"\nQAOA execution failed: {exc}")
        return {}

    qaoa_scores = {}
    for bitstring, count in counts.items():
        bits = [int(bit) for bit in bitstring[::-1].zfill(n)]
        qaoa_scores["".join(str(bit) for bit in bits)] = cut_value_for_partition(bits, edges)

    print("\n========== QAOA APPROXIMATE CUT VALUES ==========")
    for bit_string, cut_value in sorted(qaoa_scores.items()):
        print(f"{bit_string} -> {cut_value:.2f}")

    best_qaoa = max(qaoa_scores.items(), key=lambda item: item[1])
    print("\nQAOA best assignment:")
    print("Binary:", best_qaoa[0])
    print("Approximate cut value:", best_qaoa[1])

    return qaoa_scores


def main():
    n, edges = read_graph()
    if n == 0 or not edges:
        print("No valid edges were entered.")
        return

    print("\nGraph details:")
    for i, (u, v, weight) in enumerate(edges, start=1):
        print(f"Edge {i}: {int(u)} - {int(v)} with weight {weight}")

    enumerate_all_bitstrings(n, edges)
    run_qaoa(n, edges)


if __name__ == "__main__":
    main()
