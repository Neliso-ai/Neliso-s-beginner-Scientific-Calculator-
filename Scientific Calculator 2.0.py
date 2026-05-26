import math
print("Scientific Calculator")

print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. square root")
print("6. Power")
print("7. Cos")
print("8. Sin")
print("9. Tan")

choice=(input("Enter operation: "))

if choice=='1':
	a=float(input("enter first number: "))
	b=float(input("enter second number: "))
	print("result:", a + b)
elif choice=='2':
	a=float(input("enter first number: "))
	b=float(input("enter first number: "))
	print("result:", a-b)
elif choice=='3':
	a=float(input("enter first number: "))
	b=float(input("enter second number: "))
	print("result:", a*b)
elif choice=='4':
	a=float(input("enter first number: "))
	b=float(input("enter second number: "))
	if b != 0:
		print("result:", a/b)
	else:
			print("cannot divide by zero")

elif choice=='5':
			a=float(input("enter number: "))
			print("result:", math.sqrt(a))
			
elif choice=='6':
			a=float(input("enter number: "))
			b=float(input("enter number: "))
			print("result:", math.pow(a,b))
elif choice=='7':
		a=float(input("enter number: "))
		print("result:", math.cos(a))
		
elif choice=='8':
		a=float(input("enter number: "))
		print("result:", math.sin(a))
elif choice=='9':
	a=float(input("enter number: "))
	print("result:", math.tan(a))
	
	
else:
	print("invalid syntax, try again")