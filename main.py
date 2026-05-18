# for i in range(n+1):
#     i=i+i
#     print(i)



def fibonacci(n):
    if n == 0 :
        return 0 
    elif n == 1:
        return 1
    return fibonacci(n-1)+fibonacci(n-2)


print("Fibonacci Series")
print("-----------------")

num = int(input("Enter the number of terms to be displayed: "))
for i in range(num):
    print(fibonacci(i))