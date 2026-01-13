import math

def shm(length, gravity=9.81):
    return 2 * math.pi * math.sqrt(length / gravity)

def gravity(G, M, m, R):
    return (G * M * m) / R**2

def energy(mass, speed=3.10 * 10**8):
    return mass * speed**2

def main():
    print("1. SHM")
    print("2. GRAVITY")
    print("3. ENERGY")

    choice = input("Enter your choice: ")

    if choice == "1":
        length = float(input("Enter length: "))
        print("Result:", shm(length))

    elif choice == "2":
        G = 6.67 * 10**-11
        M = float(input("Enter mass of first object: "))
        m = float(input("Enter mass of second object: "))
        R = float(input("Enter distance between objects: "))
        print("Result:", gravity(G, M, m, R))

    elif choice == "3":
        mass = float(input("Enter mass: "))
        print("Result:", energy(mass))

    else:
        print("Invalid choice")

main()
