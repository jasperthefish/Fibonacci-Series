print("Fibonacci Series")
print("-----------------")

num = int(input("Enter the number of terms to be displayed: "))
# for i in range(n+1):
#     i=i+i
#     print(i)



def fibonacci(n):
    if n <=1:
        return n
    else: 
        return(fibonacci(n-1)+fibonacci(n-2))

fibonacci(num)