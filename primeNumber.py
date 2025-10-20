def Check_prime(n):
    isPrime = True
    for i in range(2,n):
        if n % i == 0 :
            isPrime = False
    
    if isPrime:
        print("Its a prime Number ")
    
    else:
        print("Not a prime Number")


number = int(input("Enter your number : "))

Check_prime(n = number)