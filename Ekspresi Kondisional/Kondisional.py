def segi(x,y,z):
    if x == y and y == z and z == x:
        return "sama sisi"
    elif x != y and y != z and z!= x:
        return "sembarang"
    else: 
        return "sama kaki"
    

while (True) :       
    x = input()
    y = input()
    z = input()

    print(segi(int(x),int(y),int(z)))