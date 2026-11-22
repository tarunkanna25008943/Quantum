from qiskit import QuantumCircuit
 
def create_full_adder():
    full_adder = QuantumCircuit(6, name='FA')
    full_adder.ccx(1,2,4)
    full_adder.cx(1,2)
    full_adder.ccx(0,2,3)
    full_adder.cx(0,2)
    full_adder.x(3)
    full_adder.x(4)
    full_adder.ccx(3,4,5)
    full_adder.x(5)
    full_adder = full_adder.to_gate()
    return full_adder
 