class Category:   
    def __init__(self, category):
        self.name = category
        self.ledger = []
        self.balance = 0
    
    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})
        self.balance += amount

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.balance -= amount
            self.ledger.append({"amount": -amount, "description": description})
            return True
        else:   
            return False

    def get_balance(self):
        return self.balance

    def transfer(self, amount, destination):
        if self.check_funds(amount):
            self.withdraw(amount, "Transfer to " + destination.name)
            destination.deposit(amount, "Transfer from " + self.name)
            return True
        else:
            return False

    def check_funds(self, amount):
        if amount > self.balance:
            return False
        else:
            return True

    def on_print(self):
        left_char  = ((30-len(self.name))//2)
        right_char = (30-(left_char+len(self.name)))
        title = left_char*'*' + self.name + '*'*right_char

        line = ''
        width = ''
        for item in self.ledger:
            description = item['description'][:23]
            amount = float(item['amount'])
            width  = 30 - len(description)

            line += '\n' + description + str('%.2f' % amount).rjust(width)

        return title + line + "\n" + 'Total: ' + '%.2f' % self.balance

    def __str__(self):
        return self.on_print()

def create_spend_chart(*categories):
    total_spent = 0
    pct_list  = []
    for category in categories:
        for i in category.ledger:
            if i['amount'] < 0:
                total_spent += i['amount']*(-1)
    
    for category in categories:
        total_withdrawals = 0
        pct = 0
        for i in category.ledger:
            if i['amount'] < 0:
                total_withdrawals += i['amount']*(-1)
        pct = int((total_withdrawals/total_spent*10))*10
        pct_list.append(pct)


    title = "Percentage spent by category"



food = Category("Food")
food.deposit(1000, "initial deposit")
food.withdraw(10.15, "groceries")
food.withdraw(15.89, "restaurant and more food for dessert")
clothing = Category("Clothing")
food.transfer(50, clothing)
clothing.withdraw(25.55)
clothing.withdraw(100)
auto = Category("Auto")
auto.deposit(1000, "initial deposit")
auto.withdraw(15)
print(create_spend_chart(food, clothing, auto))

# print(food)
# print(clothing)
# print(auto)

