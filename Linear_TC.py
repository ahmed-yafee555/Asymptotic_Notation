def bigO_N(n):
    iteration = 0
    sum = 0
    for i in range(1,n+1):
        sum += 1
        iteration += 1
    print(f"Total iteration taken by the code to add numbers upto {n} iteration = {iteration} and sum = {sum}")


bigO_N(2)
bigO_N(20)
bigO_N(2000)
bigO_N(50000000)
print("So as the iteration count always remains as same as the input count so the time complexity of this algo is linear")