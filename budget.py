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
    length_names = []
    namelists = []
    bars = []
    for category in categories:
        for i in category.ledger:
            if i['amount'] < 0:
                total_spent += i['amount']*(-1)

        length_names.append(len(category.name))
    
    for category in categories:
        total_withdrawals = 0
        pct = 0
        letters_list = []
        bars_list = []

        for i in category.ledger:
            if i['amount'] < 0:
                total_withdrawals += i['amount']*(-1)
        pct = int((total_withdrawals/total_spent*10))*10
        pct_list.append(pct)
        
        for i in range(100,-10,-10):
            if i > pct:
                bars_list.append(' ')
            else: 
                bars_list.append('o')
        bars.append(bars_list)

        longest_name = max(length_names)
        if len(category.name) < longest_name:
            n_spaces = longest_name - len(category.name)
            new_name = category.name+' '*n_spaces
            for letter in new_name:
                letters_list.append(letter)
        else:
            for letter in category.name:
                letters_list.append(letter)
        
        namelists.append(letters_list)


    title = "Percentage spent by category\n"
    top = ''
    counter = 0
    for num in range(100,-10,-10):
        top += str(num).rjust(3) + '| '
        for i in range(len(bars)):
            top += bars[i][counter] + ' '*2
        top += '\n'
        counter += 1
    
    dasher = ' '*4 + '-'*(3*len(bars)+1) + '\n'

    bottom = ''
    for i in range(max(length_names)):
        bottom += ' '*5
        for name in namelists:
            bottom  += name[i] + ' '*2
        bottom += '\n'
    


        

    return title + top + dasher + bottom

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

