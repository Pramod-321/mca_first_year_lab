n = int(input("Enter n: "))

previous = 0

for i in range(n):
    current = i
    total = current + previous

    print("Current:", current,
          "Previous:", previous,
          "Sum:", total)

    previous = current