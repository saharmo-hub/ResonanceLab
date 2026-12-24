
from functions import * 
from GUI import run_gui
print("WELCOME TO WPT SIMULATOR")
print("\nChoose Input Method:")
print("1. Manual Input")
print("2. File Input")
print("3. GUI")
choice = input("Enter your choice: ")
if choice == '1':
 circuit, f_min, f_max, step = get_user_inputs()
elif choice == '2':
 filename=input('Enter File Name :').strip()
 circuit, f_min, f_max, step = read_input_file(filename)
elif choice == '3':
 run_gui()
else:
 if choice != '3'or choice!='1'or choice!='2':
  print("Invalid Input Choice")
if choice == '1' or choice == '2':
 results = frequency_sweep(circuit, f_min, f_max, step)
 best_result = find_optimum(results)
 print("\nChoose Output Method:")
 print("1. Terminal")
 print("2. GUI")
 output_choice = input("Enter your choice: ")
 if output_choice == '1':
  display_and_save_results(results, best_result, "simulation_results.txt")
 elif output_choice == '2':
  run_gui(results, best_result)
 else:
  print("Invalid Output Choice")
