# operataors and symbols
# and - &
# or - |
# not - ~
# xor - ^
# right shift - >>
# left shift - <<


def evenodd(n):
    if n&1==1:
        print("odd")
    else:
        print("even")

t=int(input("input test cases"))
while t:
    n=int(input("enter number"))
    evenodd(n)
    t=t-1