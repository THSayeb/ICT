import matplotlib.pyplot as plt

i = int(input("Enter the number of numbers you want to add: "))
num = []
addition = 0
substraction = i * 100
multiplication = 1

for j in range(i):
    x = int(input(f"Enter number {j+1} (range 1-100): "))
    addition += x
    multiplication *= x
    substraction -= x
    num.append(x)

print(f"Total of the numbers = {addition}")
print(f"If the goal addition is {i*100}, then {substraction} is remaining")
print(f"Multiplication of numbers = {multiplication}")
print(f"Average number = {addition/i}")
print(f"Modulus = {substraction % i}")

plt.plot(num)
plt.show()