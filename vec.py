x=list(map(int,input("Enter first vector:").split()))
y=list(map(int,input("Enter second vector:").split()))
dot_prod=sum(a*b for a,b in zip(x,y))
print("Dot Product:",dot_prod)
