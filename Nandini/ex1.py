class nan:
    def add(self):
        n1=200
        n2=400
        return(n1+n2)

    def multiply(self):
        n1=200
        n2=400
        return(n1*n2)

obj = nan()
out = obj.add()
multiply_out = obj.multiply()
print(f" Addition of two numbers is : {out}")
print(f" Multiplication of two numbers is : {multiply_out}")