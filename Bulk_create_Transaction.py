import json
import os
import django
import random       

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Bank.settings')
django.setup()

import json
from faker import Faker
from django.db import models 
from Banking.models import *


def main():

    fake = Faker()
    data=[]
    
    # for i in range(100):
    #     data.append({
    #         "transaction_type": random.choice(["Deposit", "Withdrawl", "Transafer"]),
    #         "amount": round(random.uniform(10.00, 500000.00), 2),
    #         "timestamp": fake.date_time_this_year().isoformat(),  
    #     })

    #     with open('transaction.json', "w") as f:
    #         json.dump(data, f, indent=4)

    #     print("transaction JSON GENERATED!")

    account = list(Account.objects.all())

    with open("transaction.json", "r") as f:
        data = json.load(f)

        for item in data:
            common_account = random.choice(account)
            Transaction.objects.create(
                account = common_account,
                transaction_type = item["transaction_type"],
                amount = item["amount"],
                timestamp = item["timestamp"],
            )

    print("Data inserted successfully!")


if __name__ == "__main__":
    main()