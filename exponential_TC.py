def squareTime(n):
    iteration = 0
    for i in range(1,n+1):
        for i in range(1, n+1):
            iteration+=1
    
    
    print(f"When n={n}and the number of iteration={iteration}")

squareTime(2)
squareTime(30)
squareTime(400)
squareTime(1000)
squareTime(50000)
squareTime(50000000)
print("So as the iteration count always becomes square of the  input so the time complexity of this algo is exponential: O(n2)")