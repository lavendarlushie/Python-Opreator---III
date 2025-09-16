x=5
if (type(x) is int ) :
    print("true")
else:
    print("false")

x=0.8
if (type(x) is not float ) :
    print("true")
else:
    print("false")    


x=20
y=20

if x is y :
    print("X and Y same identity")

y=25
if x is not y :
    print("X and Y have not same identity")