import random

def spin_row():
    symbols = ["🍒", "🍋", "🍇", "🔔", "🌟"]
    
    return [random.choice(symbols) for _ in range(3)]
def print_row(row):
    print("-------------")
    print(" | ".join(row))
    print("-------------")

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == "🍒":
            return bet * 2
        elif row[0] == "🍋":
            return bet * 3
        elif row[0] == "🍇":
            return bet * 4
        elif row[0] == "🔔":
            return bet * 5
        elif row[0] == "🌟":
            return bet * 7
    return 0

def main():
    balance = 100
    symbols = ["🍒", "🍋", "🍇", "🔔", "🌟"]
    
    print("=======Welcome to the slot machine=======")
    print (f"list of symbols: {', '.join(symbols)}")
    print("=========================================")
    
    while balance > 0:
        print (f"Your current balance is: ${balance}")
        
        bet = input("Enter amount to bet: ")
        if not bet.isdigit():
            print("Invalid input. Please enter a number.")
            continue
            
        bet = int(bet)
        if bet > balance:
            print("insufficient balance")
            continue
        
        if bet <= 0:
            print("Bet must be greater than zero.")
            continue
        
        balance -= bet
        
        row = spin_row()
        print("Spinning...\n")
        print_row(row)
        
        payout = get_payout(row, bet)
        if payout > 0:
            print(f"Congratulations! You won ${payout}!")
            balance += payout
        else:
            print("Sorry, you lost this round.")
            
        play_again = input("Do you want to play again? (y/n): ")
        if play_again.lower() != 'y':
            print("Thanks for playing! Goodbye!")
            break
        
if __name__ == "__main__":
    main()