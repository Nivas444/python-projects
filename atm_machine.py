import guess_pass_game
class ATM:
	def __init__(self, initial_balance=1000):
		self.balance = initial_balance

	def check_balance(self):
		print(f"Your current balance is: {self.balance}")

	def deposit(self):
		amount = float(input("Enter amount to deposit: "))
		if amount > 0:
			self.balance += amount
			print(f"Deposited {amount}. New balance: {self.balance}")
		else:
			print("Invalid deposit amount.")

	def withdraw(self):
		amount = float(input("Enter amount to withdraw: "))
		if amount > 0 and amount <= self.balance:
			self.balance -= amount
			print(f"Withdrawn {amount}. New balance: {self.balance}")
		elif amount > self.balance:
			print("Insufficient balance.")
		else:
			print("Invalid withdrawal amount.")

def main():
	atm = ATM()
	while True:
		print("\nATM Menu:")
		print("1. Check Balance")
		print("2. Deposit Money")
		print("3. Withdraw Money")
		print("4. Exit")
		choice = input("Enter your choice: ")
		if choice == '1':
			atm.check_balance()
		elif choice == '2':
			atm.deposit()
		elif choice == '3':
			atm.withdraw()
		elif choice == '4':
			print("Thank you for using the ATM. Goodbye!")
			break
		else:
			print("Invalid choice. Please try again.")

if __name__ == "__main__":
	main()
guess_pass_game.play_game()