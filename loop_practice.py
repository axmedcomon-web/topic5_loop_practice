# Name Ahmed
for n in range(1, 11):
    print("7 x", n, "=", 7 * n)

total = 0
for n in range(1, 101):
    total = total + n
print("Sum 1 to 100:", total)

for n in range(10, 0, -2):
    print(n, end=" ")
print("Go!")

savings = [150, 200, 0, 350, 100, 250, 50]
week_total = 0
no_saving_days = 0
for amount in savings:
    week_total = week_total + amount
    if amount == 0:
        no_saving_days = no_saving_days + 1
print("Week total:", week_total)
print("Days with no saving:", no_saving_days)

PIN = "2468"
attempts = 0
unlocked = False
while attempts < 3:
    guess = input("Enter PIN: ")
    attempts = attempts + 1
    if guess == PIN:
        unlocked = True
        break
    else:
        print("Wrong PIN")
if unlocked:
    print("Unlocked after", attempts, "attempts")
else:
    print("Phone locked")

for amount in savings:
    if amount == 0:
        continue
    if amount >= 300:
        break
    print("Saved", amount)

for row in range(1, 5):
    for star in range(row):
        print("*", end="")
    print()