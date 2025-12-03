

def area_of_circle():
    pi = 3.14
    radius = float(input("Enter the radius of the circle: "))
    area = pi * radius * radius
    print(f"The area of the circle is: {area}" )

def area_of_square():
    length = float(input("Enter the side length of the square: "))
    area = length * length
    print(f"The area of the square is: {area}" )

def area_of_rectangle():
    length = float(input("Enter the length of the rectangle: "))
    width = float(input("Enter the width of the rectangle: "))
    area = length * width
    print(area)

def potential_energy():
    mass = float(input("Enter the mass of the object.: "))
    height = float(input("Enter the height of the object.: "))
    print("choose g:")
    print("1-> 10.0")
    print("2-> 9.80")
    choice = int(input("pick 1 or 2:"))
    g= 10.0 if choice == 1 else 9.80
    potential_energy= mass * g* height
    print(f"The Potential Energy is: {potential_energy}" )

def wave_speed():
    lam = float(input("Enter the wavelength(λ): "))
    f = float(input("Enter the frequency(f): "))
    wave_speed= f* lam
    print(f"The Wavelength is: { wave_speed}" )

def kinetic_energy():
    m = int(input("Enter a value for mass: "))
    v = float(input("enter the value for velocity:"))
    num = 0.5
    kinetic_energy= num * m * v * v
    print(f"The kinetic energy is: {kinetic_energy}" )

# ----------------------------

#           Main

# ----------------------------


def main():
    print("Choose a calculation to perform:")
    print()
    print("1. Area of a Circle")
    print()
    print("2. Area of a Square")
    print()
    print("3. Area of a Rectangle")
    print()
    print("4. Potential Energy")
    print()
    print("5. Momentum")
    print()
    print("6. Kinetic Energy")

    choice = input("Enter the number of your choice: ")
    
    if choice == '1':
        area_of_circle()
    elif choice == '2':
        area_of_square()
    elif choice == '3':
        area_of_rectangle()
    elif choice == '4':
        potential_energy()
    elif choice == '5':
        wave_speed()
    elif choice == '6':
        kinetic_energy()
    else:
        print("Invalid choice. Please try again.")

main()