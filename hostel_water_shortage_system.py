print("HOSTEL WATER SHORTAGE SYSTEM")

print("1. Water Available")
print("2. Low Water Supply")
print("3. No Water")

choice = int(input("Enter your choice: "))

if choice == 1:
    print("Water supply is normal.")
elif choice == 2:
    print("Water supply is low. Please inform hostel management.")
elif choice == 3:
    print("No water supply. Please contact maintenance.")
else:
    print("Invalid choice.")
