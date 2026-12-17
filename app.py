message = "WELCOME!"

heart = []
for y in range(15, -15, -1):
    row = ""
    for x in range(-30, 30):
        formula = ((x * 0.04) ** 2 + (y * 0.1) ** 2 - 1) ** 3 - (x * 0.04) ** 2 * (y * 0.1) ** 3
        row += "*" if formula <= 0 else " "
    heart.append(row)

mid_row = len(heart) // 2 - 2
start_col = (len(heart[mid_row]) - len(message)) // 2
heart[mid_row] = (
    heart[mid_row][:start_col]
    + message
    + heart[mid_row][start_col + len(message):]
)

# Print in red (supported in VS Code's terminal)
for line in heart:
    print(f"\033[91m{line}\033[0m")