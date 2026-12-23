

print("   COGNIFYZ NUMBER PATTERN GENERATOR")


print("\n1. Increasing Number Triangle")
print("2. Repeated Number Triangle")
print("3. Number Pyramid")

choice = int(input("\nEnter your choice (1-3): "))

rows = int(input("Enter number of rows: "))

if rows <= 0:
    print("Please enter a positive number.")

elif choice == 1:
    print("\nIncreasing Number Triangle")

    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

elif choice == 2:
    print("\nRepeated Number Triangle")

    for i in range(1, rows + 1):
        for j in range(i):
            print(i, end=" ")
        print()

elif choice == 3:
    print("\nNumber Pyramid")

    for i in range(1, rows + 1):
        for j in range(rows - i):
            print(" ", end=" ")

        for j in range(1, i + 1):
            print(j, end=" ")

        print()

else:
    print("Invalid choice! Please select 1, 2, or 3.")

print("\nThank you for using Cognifyz Pattern Generator!")
