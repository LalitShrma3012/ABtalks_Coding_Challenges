N = int(input("Enter a number"))
with open("DAY6_output.txt", 'w') as f:
    for i in range(1, N+1):
        if(i%3==0 and i%5==0):
            result = "FizzBuzz"
        elif i%3==0:
            result = "Fizz"
        elif i%5==0:
            result = "Buzz"
        else:
            result = str(i)
        print(result)
        f.write(result + "\n")