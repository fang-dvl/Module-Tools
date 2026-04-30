from dataclasses import dataclass
from enum import Enum
import sys


class OperatingSystem(Enum):
    MACOS = "macOS"
    ARCH = "Arch Linux"
    UBUNTU = "Ubuntu"


@dataclass(frozen=True)
class Person:
    name: str
    age: int
    preferred_operating_system: OperatingSystem


@dataclass(frozen=True)
class Laptop:
    id: int
    manufacturer: str
    model: str
    screen_size_in_inches: float
    operating_system: OperatingSystem


# Laptop inventory
laptops = [
    Laptop(1, "Dell", "XPS", 13, OperatingSystem.ARCH),
    Laptop(2, "Dell", "XPS", 15, OperatingSystem.UBUNTU),
    Laptop(3, "Dell", "XPS", 15, OperatingSystem.UBUNTU),
    Laptop(4, "Apple", "MacBook", 13, OperatingSystem.MACOS),
]


# Convert user input into an OperatingSystem enum
def convert_os(text):
    text = text.strip().lower()

    if text == "macos" or text == "mac":
        return OperatingSystem.MACOS
    elif text == "arch" or text == "arch linux":
        return OperatingSystem.ARCH
    elif text == "ubuntu":
        return OperatingSystem.UBUNTU
    else:
        print("Error: invalid operating system input", file=sys.stderr)
        sys.exit(1)


# Find laptops that match the user's preferred OS
def find_laptops(person):
    result = []

    for laptop in laptops:
        if laptop.operating_system == person.preferred_operating_system:
            result.append(laptop)

    return result


# Count how many laptops exist for each operating system
def count_os():
    mac = 0
    arch = 0
    ubuntu = 0

    for laptop in laptops:
        if laptop.operating_system == OperatingSystem.MACOS:
            mac += 1
        elif laptop.operating_system == OperatingSystem.ARCH:
            arch += 1
        elif laptop.operating_system == OperatingSystem.UBUNTU:
            ubuntu += 1

    return mac, arch, ubuntu


# input

name = input("Enter your name: ")

age_input = input("Enter your age: ")
try:
    age = int(age_input)
except:
    print("Error: age must be a number", file=sys.stderr)
    sys.exit(1)

os_input = input("Enter OS (macOS / Arch Linux / Ubuntu): ")
os = convert_os(os_input)

person = Person(name=name, age=age, preferred_operating_system=os)

# Find matching laptops
matches = find_laptops(person)

print("Number of matching laptops:", len(matches))

# Count laptops per operating system
mac, arch, ubuntu = count_os()

# Get number of laptops for user's OS
if person.preferred_operating_system == OperatingSystem.MACOS:
    user_count = mac
elif person.preferred_operating_system == OperatingSystem.ARCH:
    user_count = arch
else:
    user_count = ubuntu

# Find most available operating system
max_count = mac
best_os = "macOS"

if arch > max_count:
    max_count = arch
    best_os = "Arch Linux"

if ubuntu > max_count:
    max_count = ubuntu
    best_os = "Ubuntu"

# Suggest better option if available
if best_os != person.preferred_operating_system.value:
    print("Tip: If you're willing to use", best_os,
          "you have a higher chance of getting a laptop (more available)")