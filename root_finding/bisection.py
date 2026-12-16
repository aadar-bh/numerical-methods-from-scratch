import math
import numpy as np
import matplotlib.pyplot as plt

print('Solving non-linear eqn by bisection method')
print('--------------------------------------------')

def f(x):
    return x * np.log(x)-12

def bisection(f, a, b, e):
    condition = True
    iteration = 0
    print('---------------------------------------------')
    print('iter     a         b         c        f(c)')
    print('---------------------------------------------')
    while condition:
        c = (a + b) / 2
        print('%2d   %0.5f   %0.5f   %0.5f   %0.5f' % (iteration, a, b, c, f(c)))
        print('---------------------------------------------')
        
        if f(a) * f(c) < 0.0:
            b = c
        else:
            a = c
            
        iteration = iteration + 1
        condition = abs(f(c)) >= e
        
    print('An approximate root is c = %0.7f' % c)

a = float(input('Enter lower value of interval a='))
b = float(input('Enter upper value of interval b='))
e = float(input('Enter maximum tolerable error ='))

if f(a) * f(b) > 0.0:
    print('Interval does not bracket root')
    print('Choose another guess')
else:
    bisection(f, a, b, e)


# Graphical solution
x = np.linspace(1, 10, 100)
y = x * np.log(x) - 12
plt.plot(x, y)
plt.title('Graphical Solution')
plt.axhline(0, color='red', linestyle='--')
plt.grid(True)
plt.show()


