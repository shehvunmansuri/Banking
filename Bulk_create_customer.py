import json
import os
import django
import random       

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Bank.settings')
django.setup()

import json
from faker import Faker
from django.db import models 
from Banking.models import Customer

def main():

    fake = Faker()
    data =[]

    # for i in range(100):

    #     data.append({
            # "name": fake.company(),
    #         "account_number": str(random.randint(1000000000, 9999999999)),
    #         "account_type": random.choice(["Savings", "Checking", "Business"]),
    #         "balance": round(random.uniform(1000.00, 100000.00)),
    #         })


    # with open("customer.json", "w") as f:
    #     json.dump(data, f, indent=4)

    # print("✅ customer.json generated!")


    with open("customer.json", "r") as f:
        data = json.load(f)

    for item in data:
        Customer.objects.create(
            name = item["name"],
            account_number = item["account_number"],
            account_type = item["account_type"],
            balance =  item["balance"],
        )
    print("✅ Data inserted successfully!")
if __name__ == "__main__":
    main()