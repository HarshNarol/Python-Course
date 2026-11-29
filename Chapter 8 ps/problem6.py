def inch_to_cms(inch):
    return inch * 2.54

n = int(input("Enter length in inches: "))

print(f"The correspionding value in cms is {inch_to_cms(n)}")