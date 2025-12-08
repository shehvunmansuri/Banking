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
    #         "account_number": fake.unique.bothify(text='ACCT#######'),
    #         "account_type": random.choice(["Savings", "Checking", "Business", "Joint"]),
    #         "balance": round(random.uniform(100.00, 10000.00), 2),
    #     })

    #     with open('account.json', "w") as f:
    #         json.dump(data, f, indent=4)

    #     print("account JSON GENERATED!")

    customer = list(Customer.objects.all())
    branch = list(Branch.objects.all())
    with open("account.json", "r") as f:
        data = json.load(f)     

    for item in data:
        common_branch = random.choice(branch)
        common_customer = random.choice(customer)
        Account.objects.create(
            customer_name = common_customer,
            branch = common_branch,
            account_number = item["account_number"],
            account_type = item["account_type"],
            balance = item["balance"],
        )
    print("Data inserted successfully!")


if __name__ == "__main__":
    main()