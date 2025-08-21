import random

MAX_LINES = 3
MIN_BET = 1
ROWS = 3
COLS = 3

symbol_count = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8
}

symbol_value = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2
}

def check_winnings(columns, lines, bet, values):
    winnings = 0
    winnings_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winnings += values[symbol] * bet
            winnings_lines.append(line)

    return winnings, winnings_lines

def get_slotmachine_spin(rows, cols, symbols):
   all_symbols = []
   for symbol, symbol_count in symbols.items():
       for _ in range(symbol_count):
           all_symbols.append(symbol)

   columns = []
   for _ in range(cols):
       column = []
       current_symbols = all_symbols[:]
       for _ in range(rows):
           value= random.choice(current_symbols)
           current_symbols.remove(value)
           column.append(value)

       columns.append(column)

   return columns

def print_slotmachine(columns):
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row], end=" | ")
            else:
                print(column[row], end="")
        print()

def deposit():
    while True:
        amount= input("Enter the amount to deposit: $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("Deposit Amount should be greater than 0.")
        else:
            print("Invalid input. Please enter a valid amount.")
    return amount

def get_the_number_lines():
    while True:
        lines = input(f"Enter the number of lines to bet (1 to {MAX_LINES}): ")
        print("Note: Your bet will be multiplied by the number of lines.\n Eg: If you choose 3 lines with each bet $5, your total bet will be $15.")

        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                return lines
            else:
                print(f"Please enter a number between 1 and {MAX_LINES}.")
        else:
            print("Invalid input. Please enter a valid number.")
    return lines

def get_bet(balance, lines):
    MAX_BET = balance / lines
    while True:
        bet = input("Enter the bet amount for each lines ): $")
        if bet.isdigit():
            bet = int(bet)
            if MIN_BET <= bet <= int(MAX_BET):
                return bet
            elif balance <= 1 and MAX_BET < 1:
                return bet
            elif MIN_BET > bet or bet > int(MAX_BET):
                print(f"Please enter a bet between ${MIN_BET} and ${int(MAX_BET)}.")
        else:
            print("Invalid input. Please enter a valid bet.")
    return bet
         

def spin(balance, lines):
    while True:
        bet = get_bet(balance, lines)
        total_bet = bet * lines
        if total_bet > balance:
            print(f"Insufficient balance. Your current balance is ${balance}.")
        else:
            break
    print(f"You are betting ${bet} on {lines} lines. Total Bet is ${total_bet}. Remaining Balance is ${balance - total_bet}.")

    slots = get_slotmachine_spin(ROWS, COLS, symbol_count)
    print_slotmachine(slots)
    winnings , winnings_lines = check_winnings (slots, lines, bet, symbol_value)
    print(f" You won ${winnings} on lines:", *winnings_lines)
    return winnings - total_bet

def main():
    
    balance = deposit()
    lines = get_the_number_lines()
    while True:
        print(f"Current Balance: ${balance}")
        answer = input("Press Enter to spin (or type 'q' to quit): ")
        if answer == 'q':
            break
        balance += spin(balance, lines)
    print(f"Your left with ${balance}.")
main()