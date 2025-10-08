print("hello world")
# this is a comment
# ughgtokjejkghjhwgrwshg;jghekgjwgh
print("""samuel
netflix
holy bible
laptop""")

# a=16
# b=2
# c=13
# d=1

# class_score=a+b+c+d
# print(class_score)
a=13
b=6
c=2
d=13
result=(b+c)+d
print(result)

result2=b/c
print(result2)
r=7
t=5
print(r/t)


#ROUND DIVISION
#16by5dividedby3
i=16
j=5
k=3
result_4=i*j/k
result_5=round(result_4)
print(result_5)


#floor division(//) no number after the decmal point shows
m=16
n=5
print(m//n)


#modulo (%) just looking for the remainder
P=r%t
print(P)


#Exponentiation (**)
M=6
N=2
print(6**2)


# comparison Operations
# Equal to (==)
#  M==N:
#     print("the variables hold the same values")
# else:
#     print("the variables do not hold the same values")

    
user_input1=('input password')
user_input2=('confirm password')
if user_input1==user_input2:
      print("access granted")
else:
      print("access denied")

#f refers to a formatted string SO MORE OR LESS LIKE IF YOU WANT TO PUT YOUR VALUE IN A  SENTENCE 
predefined_remainder = 4

#two inputs for A
inputa1=float(input("Enter the first number for A:"))
inputa2=float(input("Enter the second number for A:"))
A= inputa1 + inputa2
print(f"\nThe sum of {inputa1} + {inputa2}={A}" )

#taking inputs for B
inputb1=float(input("Enter the first number for B:" ))
inputb2=float(input("Enter the second number for B:" ))
inputb3=float(input("Enter the third number for B:" ))
B=inputb1 + inputb2 + inputb3
print(f"\nThe sum of {inputb1} + {inputb2} ={B}")

remainder= A % B
print("\n{A}%{B}= {remainder}")

if predefined_remainder == remainder:
      print("remainders match")
else:
      print("remainders do not match")

w=16
h=3
K=(w//h)
print(K)

Y=17
V=21
O=V%Y
print(O)
 
print(V**Y)

#still on comparison operations but not equal to(!=)
if V != Y:
      print("v and Y are not equal")
else:
      print("V and Y are equal")


#greater than(comparion operations)
if V > Y:
      print("V is greater than Y")
else:
      print("V is less than Y")


# Bitwise operations 
# a.Bitwise AND: &
# b.Bitwise OR: |
# c.Bitwise NOT: ~

binary_a= 10 #1010
binary_b= 5  #0101

# a.Bitwise AND: &
binary_result= binary_a &binary_b
print(binary_result) 



binary_c= 20 #10100
binary_d= 15 #1111

# a.Bitwise AND: &
binary_result= binary_c &binary_d
print(binary_result)

binary_c= 20 #10100
binary_d= 15 #1111


# b. Bitwise OR: |
binary_result= binary_c |binary_d
print(binary_result)


binary_a= 10 #1010


# c. Bitwise NOT: ~
binary_result= ~binary_a
print(binary_result)








       
















