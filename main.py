# Write a program to print the 
# numbers in reverse order beginning from the number entered by the user.

first_num = int(input("Enter a number: "))
for i in reversed(range(0,first_num+1)):
    print(i)
