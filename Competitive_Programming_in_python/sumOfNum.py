#sum upto n natural numbers

def sum1(n): 
    # 0(1)
    return (n)*(n+1)//2

def sum2(n): 
    # O(n)
    sm=0
    for i in range(1,n+1):
        sm=sm+i
    return sm

t=int(input())
while t:
    n=int(input())
    print("sum1 executed{}".format(sum1(n)))
    print("sum2 executed{}".format(sum2(n)))
    t=t-1

# note: time complexity  o(n) > o(1)
# o(1) program is more efficient
