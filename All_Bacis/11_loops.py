# while and for loops

# while loops
# x=0
# while (x<=5):
#     print(x)
#     x=x+1


# for loops
# for x in range(5,10):
#     print(x)

# array
days = ["mon","tue","wed","thu","fri","sat","sun"]
for d in days:
    # if (d=="sun"):break       #loop stops
    if (d=="sun"): continue     #skips d
    print(d)