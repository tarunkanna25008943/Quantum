from qiskit import QuantumCircuit

def createHalfAdder():
    hlf_adder = QuantumCircuit(3, name='HA')
    hlf_adder.ccx(0, 1, 2)
    hlf_adder.cx(0,1)
    hlf_adder = hlf_adder.to_gate()
    return hlf_adder