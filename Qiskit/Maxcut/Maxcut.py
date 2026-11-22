def calculate_cut_value(binary: str, edges: list[tuple[int, int]]) -> int:
    """Calculate the Max-Cut cost for one bitstring."""
    total = 0
 
    for i, j in edges:
        # Ensure each edge refers to a node represented in the bitstring.
        if not (0 <= i < len(binary) and 0 <= j < len(binary)):
            raise ValueError(f"Edge ({i}, {j}) must refer to nodes from 0 to {len(binary) - 1}.")
 
        # Node 0 is the rightmost bit; convert bit values to spins (+1 or -1).
        zi = 1 if binary[-(i + 1)] == "0" else -1
        zj = 1 if binary[-(j + 1)] == "0" else -1
 
        # Add 1 when the endpoint bits differ, otherwise add 0.
        total += (1 - zi * zj) // 2
 
    # Return the number of edges cut by this bitstring.
    return total
 
 
def main() -> None:
    # Read the graph size before collecting its edges.
    edge_count = int(input("Enter number of Edges: "))
    node_count = int(input("Enter the number of nodes: "))
 
    # Reject sizes that cannot describe a valid graph input.
    if edge_count < 0:
        raise ValueError("The number of edges cannot be negative.")
    if node_count < 1:
        raise ValueError("The number of nodes must be at least 1.")
 
    # Store every edge as a pair of zero-based node numbers.
    edges = []
    for _ in range(edge_count):
        i, j = map(int, input("Enter an edge (node numbers from 0): ").split())
        edges.append((i, j))
 
    # Generate every nonzero assignment of node bits.
    binary_list = [
        format(value, f"0{node_count}b")
        for value in range(1, 2**node_count)
    ]
 
    # Calculate and display the cut value for each assignment.
    cut_values = []
    for binary in binary_list:
        cut_value = calculate_cut_value(binary, edges)
        cut_values.append(cut_value)
        print(f"{binary}: Max-Cut value = {cut_value}")
 
    # Report the best cut value found among the generated assignments.
    print(f"Maximum cut value: {max(cut_values)}")
 
 
if __name__ == "__main__":
    main()
    