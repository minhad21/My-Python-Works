number = []
for i in range(1,11):
     num = int(input(f"enter number {i} = "))  # {} eta value dei 
     number.append(num)  # number variable e num er list gula add hobe

print("you entered = ",*number)  # star variable er value sudhu print kore full list na [] soho
avg = sum(number)/len(number)
print("average is = ",avg)
print("program end")


number2 = []
for i in range (1,11):
     num2  = int(input(f"enter number {i}= "))
     number2.append(num2)
print("you entered = ",*number2)
print("Largest number = " ,max(number2))
print("smallest number = ",min(number2))
print("sum of number is = ",sum(number2))
print("program end")