from math import pi , sqrt
def angular_frequency(f):
 if f<=0:
   return 'Enter Positive Frequency : '
 else:
    w=2*pi *f
    return w
######################################################
def mutual_inductance(k,l1,l2):
 if k<0 or k>1 or l1<=0 or l2<=0:
  return 'Enter Valid Values : '
 else:
   M = k * sqrt(l1 * l2)
   return M
######################################################
def resonance_frequency(l,c):
 if l<=0 or c<=0:
   return 'Enter Positive Values : '
 else:
   f0=1/(2*pi*sqrt(l*c))
   return f0
######################################################
def primary_impedance(R1,L1,w,C1):
 if R1<0 or L1<=0 or w<=0 or C1<=0:
    return 'Enter Valid Values : '
 else:
     x1 = w * L1 - 1 / (w * C1)
     Z1 = R1 + 1j * x1
     return Z1
######################################################
def secondary_impedance(R2,Rl,L2,w,C2):
 if R2<0 or Rl<0 or L2<=0 or w<=0 or C2<=0:
    return 'Enter Valid Values : '
 else:
    x2 = w * L2 - 1 / (w * C2)
    Z2 = R2 + Rl + 1j * x2
    return Z2
######################################################
def coupled_circuit(vs,Z1,w,Z2,M):
 if vs<=0 or Z1==0 or w<=0 or Z2==0 or M<0:
    return 'Enter Valid Values : '
 else:
    Z_total = Z1 + (w*M)**2 / Z2
    i1 = vs / Z_total
    i2 = - 1j * (w * M * i1) / Z2
    return i1, i2
######################################################
def input_power(vs,i1):
 if vs<=0 or i1==0:
     return 'Enter Valid Values : '
 else:
     pin = (vs * i1.conjugate()).real
     return pin
######################################################
def output_power(i2,Rl):
 if Rl<0:
     return 'Enter Valid Values : '
 else:
    pout = abs(i2)**2 * Rl
    return pout
######################################################
def losses(i1,R1,i2,R2):
 if R1<0 or R2<0 :
     return 'Enter Valid Values : '
 else:
     loss = abs(i1)**2 *R1 + abs(i2)**2 *R2
     return loss
######################################################
def efficiency(pout,pin):
 if pout<0 or pin<=0:
    return 'Enter Valid Values : '
 else:
    eff = (pout/pin)*100
    return eff
###################################################### 
def calculate_frequency_point(circuit, f):
 if f <= 0:
     return 'Enter Positive Frequency : '
 else:
        vs = circuit['vs']
        R1 = circuit['R1']
        R2 = circuit['R2']
        L1 = circuit['L1']
        L2 = circuit['L2']
        C1 = circuit['C1']
        C2 = circuit['C2']
        Rl = circuit['Rl']
        k = circuit['k']
        M = mutual_inductance(k, L1, L2)
        w = angular_frequency(f)
        Z1 = primary_impedance(R1, L1, w, C1)
        Z2 = secondary_impedance(R2, Rl, L2, w, C2)
        i1, i2 = coupled_circuit(vs, Z1, w, Z2, M)
        pin = input_power(vs, i1)
        pout = output_power(i2, Rl)
        loss = losses(i1, R1, i2, R2)
        eff = efficiency(pout, pin)
        result = {
            'frequency': f,
            'primary_current': abs(i1),
            'secondary_current': abs(i2),
            'input_power': pin,
            'output_power': pout,
            'losses': loss,
            'efficiency': eff}
        return result
#######################################################
def frequency_sweep(circuit, f_min, f_max, step):
   if f_min <= 0 or f_max <= 0 or step <= 0 or f_min > f_max:
    return 'Enter Valid Values : '
   else:
     results = []
     f = f_min
     while f <= f_max:
        result=calculate_frequency_point(circuit, f)
        results.append(result)
        f += step
     return results 
######################################################
def find_optimum(results):
  best_result=results[0] 
  for i in results:
    if i['efficiency']>best_result['efficiency']:
      best_result=i
  return best_result
###################################################### 
def get_user_inputs():
    while True:
     try:
        vs = float(input("Enter Source Voltage (V): "))
        R1 = float(input("Enter Primary Resistance (Ohms): "))
        R2 = float(input("Enter Secondary Resistance (Ohms): "))
        L1 = float(input("Enter Primary Inductance (H): "))
        L2 = float(input("Enter Secondary Inductance (H): "))
        C1 = float(input("Enter Primary Capacitance (F): "))
        C2 = float(input("Enter Secondary Capacitance (F): "))
        Rl = float(input("Enter Load Resistance (Ohms): "))
        k = float(input("Enter Coupling Coefficient (0 to 1): "))
        f_min = float(input("Enter Minimum Frequency (Hz): "))
        f_max = float(input("Enter Maximum Frequency (Hz): "))
        step = float(input("Enter Frequency Step Size (Hz): "))
        circuit = {
            'vs': vs,
            'R1': R1,
            'R2': R2,
            'L1': L1,
            'L2': L2,
            'C1': C1,
            'C2': C2,
            'Rl': Rl,
            'k': k}
        return circuit, f_min, f_max, step
     except ValueError:
        print("Invalid input. Please enter numeric values.")
###################################################### 
def read_input_file(filename):
  file=open(filename, 'r')
  lines=file.readlines()
  data={}
  for line in lines:
    parts=line.strip().split('=')
    data[parts[0]]=float(parts[1])
  file.close()
  circuit = {
    'vs': data['vs'],
    'R1': data['R1'],
    'R2': data['R2'],
    'L1': data['L1'],
    'L2': data['L2'],
    'C1': data['C1'],
    'C2': data['C2'],
    'Rl': data['Rl'],
    'k': data['k']}
  return circuit, data['f_min'], data['f_max'], data['step']
###################################################### 
def display_and_save_results(results, best_result, filename):
    file = open(filename, 'w')
    print("SIMULATION RESULTS")
    file.write("SIMULATION RESULTS\n")
    for result in results:
        output = "Frequency: " + str(result['frequency']) + " Hz\n"
        output = output + "Primary Current: " + str(result['primary_current']) + " A\n"
        output = output + "Secondary Current: " + str(result['secondary_current']) + " A\n"
        output = output + "Input Power: " + str(result['input_power']) + " W\n"
        output = output + "Output Power: " + str(result['output_power']) + " W\n"
        output = output + "Losses: " + str(result['losses']) + " W\n"
        output = output + "Efficiency: " + str(result['efficiency']) + " %\n"
        print(output, end="")
        file.write(output)
    best_output = "OPTIMUM RESULT\n"
    best_output = best_output + "Frequency: " + str(best_result['frequency']) + " Hz\n"
    best_output = best_output + "Efficiency: " + str(best_result['efficiency']) + " %\n"
    best_output = best_output + "Output Power: " + str(best_result['output_power']) + " W\n"
    best_output = best_output + "Input Power: " + str(best_result['input_power']) + " W\n"
    best_output = best_output + "Losses: " + str(best_result['losses']) + " W\n"
    print(best_output)
    file.write(best_output)
    file.close()
   
  

    

