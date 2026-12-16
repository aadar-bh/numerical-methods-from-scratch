import numpy as np
import matplotlib.pyplot as plt

print('Solving non-linear eqns by Newton Raphson Method')
print('-----------------------------------------')

def f(x):
    return np.cos(x) - x * np.exp(x)

def df(x):
    return -np.sin(x) - (1 + x) * np.exp(x)

def NRMethod(f, df, x0, E, N=30):
    condition = True
    iteration = 1 
    print('\n_______________________________')
    print('iter |   x0      |    x1   ')
    print('-------------------------------')
    
    while condition:
        if df(x0) == 0:
            print("Mathematical Error")
            return
        
        x1 = x0 - f(x0) / df(x0)
        print(f" {iteration}   | {x0:.7f} | {x1:.7f} ")
        print('-------------------------------')
        
        if abs(f(x1)) < E:
            print(f"\nThe approximate root = {x1:.7f}")
            break
            
        iteration += 1  # Increments the iteration count
        if iteration >= N:
            print("NR-Method doesn't converge")
            return
            
        x0 = x1
        condition = abs(f(x1)) >= E

# Inputs
c = float(input("Enter initial guess: "))
e = float(input("Enter tolerable error: "))

NRMethod(f, df, c, e)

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
