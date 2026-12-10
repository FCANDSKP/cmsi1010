def print_triangle(character, lines):
    for count in range(1, lines + 1):
        print(character * count)

def print_triangle_by_2(character, lines):
    for count in range(1, lines + 1, 2):
        print(character * count)

def print_triangle_upside_down(character, lines):
    for count in range(lines, 0, -1):
        print(character * count)

print_triangle(character="@", lines=2)
print_triangle(character="&", lines=13)
print_triangle(character="o", lines=5)
print_triangle_by_2(character="e", lines=8)
print_triangle_upside_down(character="l", lines=6)