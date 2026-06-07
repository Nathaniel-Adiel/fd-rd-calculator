def fixeddeposit():
    principal=int(input("Enter the principal amount: "))
    interest= float(input("Enter the annual rate of interest: "))
    time = int(input("Enter the time period in years: "))
    n = int(input("Enter the compounding frequency: "))
    m = round(principal*( 1 + interest/(n*100))**(time*n) , 2)
    print("Investment amount: ", principal)
    print("Maturity Value: ", m)
    print("Net Gain:", round(m-principal, 2))

def reccuringdeposit():
    dep = int(input("Enter the monthly deposit amount: "))
    interest= float(input("Enter the annual rate of interest: "))
    tenure = float(input("Enter the tenure in years: "))
    monthly = tenure*12
    rate = interest/100
    while True:
        option = int(input("Select what type of compounding:\n 1. Monthly Compounding\n 2. Quaterly Compounding\n 3. Half Yearly Compounding"))
        if option==1:
            i = rate/12
            m =  dep*(((1+i)**monthly - 1)/i)*(1+i)
            print("The monthly rate of interest is: ", round(i,4))
            print("The maturity value is: ", round(m,2))
            print("Net Gain: ", round(m - monthly*dep, 2))
            break
        elif option==2:
            i = rate/4
            n= monthly/3
            m = dep*(((1+i)**n - 1)/(1 -(1+i)**(-1/3)))
            print("The quaterly rate of interest is: ", round(i,4))
            print("The maturity value is: ", round(m,2))
            print("Net Gain: ", round(m - monthly*dep,2))
            break
        elif option==3:
            i = rate/2
            n= monthly/6
            m = dep*(((1+i)**n - 1)/(1 -(1+i)**(-1/6)))
            print("The half-yearly rate of interest is: ", round(i,4))
            print("The maturity value is: ", round(m,2))
            print("Net Gain: ", round(m - monthly*dep, 2))
            break
        else:
            print("Option Invalid. Please enter a valid option:")

while True:
    x =int(input("Choose Calculator: \n 1.Calculate FD Returns \n 2.Calculate RD Returns \n 3.Exit" ))
    if x==1:
        fixeddeposit()
        break
    elif x==2:
        reccuringdeposit()
        break
    elif x==3:
        print("Thank you for using the Calculator.")
        break
    else:
        print("Please enter a valid option.")