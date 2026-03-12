# take input 
print("half pyramid of stars (*):")
n = int(input("enter the number of rows:"))
# outer loop to handle the number of rows
for i in range(n):
    # inner loop to handle the number of columns
    for j in range (i + 1):
        # display result
        print ("*", end = " ")
    print()