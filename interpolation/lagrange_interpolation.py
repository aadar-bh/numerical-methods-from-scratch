import numpy as np
import matplotlib.pyplot as plt

def LagrangeInterpolation(x_value,x,y):
    n = len(x)
    sum = 0
    for i in range(n):
        product = 1
        for j in range(n):
            if i != j:
                product *= (x_value - x[j])/(x[i]-x[j])
        sum += product * y[i]
    return sum

def main():
    print("Lagrange's Interpolation Method")
    print("-" * 40)
    n=int(input("Enter the number of data points: "))
    x= np.zeros(n)
    y= np.zeros(n)
    for i in range(n):
        x[i]= float(input(f"Enter x[{i}]: "))
        y[i]= float(input(f"Enter y[{i}]: "))
    x_value = float(input("Enter a number to find y for: "))
    y_value = LagrangeInterpolation(x_value,x,y)
    print(f"The Interpolated value of {x_value} is {y_value}")
    
    plotX = np.linspace(0,5,100)
    plotY = LagrangeInterpolation(plotX,x,y)

    plt.plot(plotX, plotY)

    plt.scatter(x,y, color='red', marker = 'o', label='Given data points')
    
    plt.scatter(x_value, y_value, marker = 'x', label='Interpolated value')
    plt.grid(True)
    plt.title('Lagrange Interpolation')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.legend()
    plt.show()

main()