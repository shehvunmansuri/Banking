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
    data =[]

    # for i in range(100):

    #     data.append({
    #         "branch_name": fake.company(),
    #         "branch_code": str(random.randint(10000, 99999)),
    #         "address": fake.address(),
    #         "phone_number": f''.join(filter(str.isdigit, fake.phone_number()))[:10],        
    #         })
    #     # str(random.randint()),


    # with open("branch.json", "w") as f:
    #     json.dump(data, f, indent=4)

    # print("✅ branch.json generated!")


    with open("branch.json", "r") as f:
        data = json.load(f)

    for item in data:
        Branch.objects.create(
            branch_name = item["branch_name"],
            branch_code = item["branch_code"],
            address = item["address"],
            phone_number =  item["phone_number"],
        )
    print("✅ Data inserted successfully!")
if __name__ == "__main__":
    main()