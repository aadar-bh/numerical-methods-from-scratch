import numpy as np
import matplotlib.pyplot as plt

print('Solving non-linear eqns by Regula-Falsi Method')
print('--------------------------------------------------')

def f(x):
    return np.cos(x) - x * np.exp(x)

def R_Falsi(a, b, E, f, N=30):
    condition = True
    iteration = 1 
    print('\n__________________________________________')
    print('iter |    a      |   b       |   f(x)    |')
    print('------------------------------------------')
    
    while condition:
        if f(a) * f(b) > 0.0:
            print("Invalid guesses! Interval does not bracket root.")
            return
            
        x = a - ((a - b) * f(a)) / (f(a) - f(b))
        print(f" {iteration}   | {a:.7f} | {b:.7f} | {f(x):.7f} |")
        print('------------------------------------------')
        
        if abs(f(x)) < E:
            print(f"\nThe approximate root = {x:.7f}")
            break
            
        if f(a) * f(x) < 0.0:
            b = x
        else:
            a = x
            
        iteration += 1
        if iteration >= N:
            print("Regula-Falsi Method doesn't converge")
            return
            
        condition = abs(f(x)) >= E


a = float(input("Enter lower guess: "))
b = float(input("Enter upper guess: "))
e = float(input("Enter tolerable error: "))

R_Falsi(a, b, e, f)

# Plotting
x_vals = np.linspace(0.1, 4, 500)
plt.plot(x_vals, f(x_vals), label="$f(x) = \cos(x) - xe^x$")
plt.axhline(0, color='black', linewidth=2)
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Graph of f(x) = cos(x) - x*e^x')
plt.grid(True)
plt.legend()
plt.show()