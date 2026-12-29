class Account:
    def __init__(self):
        self.records = []
    def add(self, date, category, amount):
        self.records.append({'date': date, 'category': category, 'amount': amount})
    def show(self):
        for record in self.records:
            print(f"日期: {record['date']}, 类别: {record['category']}, 金额: {record['amount']}")
    def sum(self):
        total = sum(record['amount'] for record in self.records)
        return total
        
