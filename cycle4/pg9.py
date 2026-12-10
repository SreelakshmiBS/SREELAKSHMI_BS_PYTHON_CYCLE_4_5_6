def sum(*a):
        """program used to find the sum of numbers"""
        s=0 
        for i in a :
                s=s+i
        return s
print("1+2+3=",sum(1,2,3))
print("1+2+3+4=",sum(1,2,3,4))
print(sum.__doc__)
