def f(x):
    return 1/(1+x**2)

def TrapezoidRule(a,b,n):
    sum = f(a) + f(b)
    h = (b-a)/n
    for i in range(1,n):
        sum += 2 * f(a+i*h)
    sum = (h/2)*sum
    return sum

def Simpson_1_3(a,b,n):
    if (n%2 == 1):
        print("n must be even")
        return -1
    else:
        h = (b-a)/n
        sum = f(a) + f(b)
        sumEven, sumOdd = 0, 0
        for i in range(1,n):
            if(i%2 == 0):
                sumEven += 2 * f(a+i*h)
            else:
                sumOdd += 4 * f(a+i*h)
        sum += sumEven + sumOdd
        sum = sum * (h/3)
        return sum

def Simpson_3_8(a,b,n):
    if(n%3 != 0):
        print("n must be a multiple of 3")
        return -1
    else:
        h = (b-a)/n
        sum = f(a)+f(b)
        sum3 = 0
        sumOther = 0
        for i in range(1,n):
            if (i%3 == 0):
                sum3 += 2 * f(a+i*h)
            else:
                sumOther += 3 * f(a+i*h)
        sum += sumOther + sum3
        sum = sum * (3*h/8)
        return sum

def main():
    print("Numerical Integration")
    print("Created by Aadarsha Bhattarai")
    print("-" * 40)
    
    a = float(input("Enter the value of a: "))
    b = float(input("Enter the value of b: "))
    n = int(input("Enter the number of division(n): "))
    
    result = TrapezoidRule(a,b,n)
    print("-" * 40)
    print("Trapezoid Rule")
    print(f"The value of Integral at n = {n} is {result:.5f}")
    print("-" * 40)
    
    result = Simpson_1_3(a,b,n)
    print("Simpson's One Third Rule")
    print(f"The value of Integral at n = {n} is {result:.5f}")
    print("-" * 40)
    
    result = Simpson_3_8(a,b,n)
    print("Simpson's Three-Eighth Rule")
    print(f"The value of Integral at n = {n} is {result:.5f}")

main()
