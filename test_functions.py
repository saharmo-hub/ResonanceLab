#testing fuctions
#1-angular frequency function 
from functions import *
'''print(angular_frequency(100))
print(angular_frequency(200))
print(angular_frequency(0))
print(angular_frequency(-50))'''
#2-mutual inductance function
'''print(mutual_inductance(0.5, 0.1, 0.2))
print(mutual_inductance(0, 0.1, 0.2))
print(mutual_inductance(1, 0.1, 0.2))
print(mutual_inductance(0.5, -0.1, -0.2))'''
#3-resonance frequency function
'''print(resonance_frequency(0.1, 0.0001))
print(resonance_frequency(0, 0))'''
#4-primary impedance function
'''print(primary_impedance(2, 0.01, 1000, 0.0001))
print(primary_impedance(0, 0.01, 1000, 0.0001))
print(primary_impedance(-2, 0.01, 1000, 0.0001))
print(primary_impedance(2, 0, 1000, 0.0001))'''
#5-secondary impedance function
'''print(secondary_impedance(2, 10, 0.01, 1000, 0.0001))
print(secondary_impedance(0, 10, 0.01, 1000, 0.0001))
print(secondary_impedance(2, 0, 0.01, 1000, 0.0001))
print(secondary_impedance(-2, 10, 0.01, 1000, 0.0001))
print(secondary_impedance(2, 10, 0, 1000, 0.0001))'''
#6-coupled circuit function
'''Z1 = primary_impedance(2, 0.01, 1000, 0.0001)
Z2 = secondary_impedance(2, 10, 0.01, 1000, 0.0001)
print(coupled_circuit(12, Z1, 1000, Z2, 0.005))
print(coupled_circuit(12, Z1, 1000, Z2, 0))
print(coupled_circuit(0, Z1, 1000, Z2, 0.005))
print(coupled_circuit(12, 0, 1000, Z2, 0.005))
print(coupled_circuit(12, Z1, 0, Z2, 0.005))
print(coupled_circuit(12, Z1, 1000, Z2, -0.005))'''
#7-input power function
'''print(input_power(12, 1+2j))
print(input_power(12, 2+0j))
print(input_power(12, 0))
print(input_power(0, 1+2j))
print(input_power(-12, 1+2j))'''
#8-output power function
'''print(output_power(2+3j, 10))
print(output_power(0, 10))
print(output_power(2+3j, 0))
print(output_power(2+3j, -10))'''
#9-losses function
'''print(losses(1+2j, 2, 3+4j, 5))
print(losses(0, 2, 0, 5))
print(losses(1+2j, -2, 3+4j, 5))'''
#10-efficiency function
'''print(efficiency(80, 100))
print(efficiency(100, 100))
print(efficiency(0, 100))
print(efficiency(80, 0))
print(efficiency(-10, 100))'''
#11-frequency sweep function
'''circuit = {
    'vs': 12,
    'R1': 2,
    'R2': 2,
    'L1': 0.01,
    'L2': 0.01,
    'C1': 0.0001,
    'C2': 0.0001,
    'Rl': 10,
    'k': 0.5
}
results = frequency_sweep(circuit, 300, 301, 1)
print(results)
print("Number of results:", len(results))
print(frequency_sweep(circuit, 500, 100, 100))
print(frequency_sweep(circuit, 100, 500, 0))
print(frequency_sweep(circuit, 0, 500, 100))
#12-caculate frequency point function
circuit = {
    'vs': 12,
    'R1': 2,
    'R2': 2,
    'L1': 0.01,
    'L2': 0.01,
    'C1': 0.0001,
    'C2': 0.0001,
    'Rl': 10,
    'k': 0.5}
result = calculate_frequency_point(circuit, 300)
print(result)
print(result['frequency'])
print(result['efficiency'])
print(result['primary_current'])'''
circuit = {
    'vs': 12,
    'R1': 2,
    'R2': 2,
    'L1': 0.01,
    'L2': 0.01,
    'C1': 0.0001,
    'C2': 0.0001,
    'Rl': 10,
    'k': 0.5}
'''results = frequency_sweep(circuit, 300, 300, 2)'''
'''print(results)
print(len(results))'''
'''results = [
    {'frequency': 100, 'efficiency': 42},
    {'frequency': 200, 'efficiency': 56},
    {'frequency': 300, 'efficiency': 72},
    {'frequency': 400, 'efficiency': 68},
    {'frequency': 500, 'efficiency': 51}]
print(find_optimum(results))'''
results = frequency_sweep(circuit, 100, 500, 100)
optimum = find_optimum(results)
print(find_optimum(results))
