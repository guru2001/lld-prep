class User:
    def __init__(self, user_id, name):
        self.id = user_id
        self.name = name

class Expense:
    def __init__(self, expense_id, amount, paid_by, shared_between, description="", split_ratios=None):
        self.id = expense_id
        self.amount = amount
        self.paid_by = paid_by
        self.shared_between = shared_between
        self.description = description
        self.split_ratios = split_ratios or [1/len(shared_between)]*len(shared_between)

class Group:
    def __init__(self, group_id, name):
        self.id = group_id
        self.name = name
        self.users = []
        self.expenses = []

    def add_user(self, user):
        self.users.append(user)

    def add_expense(self, expense):
        self.expenses.append(expense)

class Ledger:
    def __init__(self):
        self.balances = {}  # {user1: {user2: amount}}

    def add_expense(self, expense):
        for idx, user in enumerate(expense.shared_between):
            if user == expense.paid_by:
                continue
            split_amt = expense.amount * expense.split_ratios[idx]
            self.balances.setdefault(user, {}).setdefault(expense.paid_by, 0)
            self.balances[user][expense.paid_by] += split_amt

    def show_balances(self):
        # Calculate net balances
        net_balances = {}
        for u1 in self.balances:
            for u2, amt in self.balances[u1].items():
                net_balances.setdefault(u1, {}).setdefault(u2, 0)
                net_balances[u1][u2] = amt
        # Minimize transactions
        for u1 in list(net_balances.keys()):
            for u2 in list(net_balances[u1].keys()):
                if u2 in net_balances and u1 in net_balances[u2]:
                    if net_balances[u1][u2] > net_balances[u2][u1]:
                        net_balances[u1][u2] -= net_balances[u2][u1]
                        del net_balances[u2][u1]
                    else:
                        net_balances[u2][u1] -= net_balances[u1][u2]
                        del net_balances[u1][u2]
        # Print balances
        for u1 in net_balances:
            for u2, amt in net_balances[u1].items():
                if amt > 0:
                    print(f"{u1} owes {u2}: {amt:.2f}")

class SplitwiseSystem:
    def __init__(self):
        self.users = {}
        self.groups = {}
        self.ledger = Ledger()
        self.expense_counter = 0
        self.group_counter = 0

    def add_user(self, name):
        user = User(len(self.users)+1, name)
        self.users[name] = user
        return user

    def create_group(self, group_name):
        group = Group(self.group_counter+1, group_name)
        self.groups[group_name] = group
        self.group_counter += 1
        return group

    def add_expense(self, group_name, amount, paid_by, shared_between, description="", split_ratios=None):
        self.expense_counter += 1
        expense = Expense(self.expense_counter, amount, paid_by, shared_between, description, split_ratios)
        group = self.groups[group_name]
        group.add_expense(expense)
        self.ledger.add_expense(expense)

# Example Usage

def execute(cmd: str, s: SplitwiseSystem):
    if cmd == "add_user":
        name = input("Enter user name: ")
        s.add_user(name)
    elif cmd == "create_group":
        name = input("Enter group name: ")
        s.create_group(name)
    elif cmd == "add_expense":
        group_name = input("Enter group name: ")
        amount = float(input("Enter amount: "))
        paid_by = input("Enter paid by: ")
        shared_between = input("Enter shared between: ").split(",")
        description = input("Enter description: ")
        split_ratios = input("Enter split ratios: ").split(",")
        s.add_expense(group_name, amount, paid_by, shared_between, description, split_ratios)
    elif cmd == "show_balances":
        s.ledger.show_balances()
    else:
        print("Invalid command")

while True:
    cmd = input("Enter command: ")
    execute(cmd, s)

