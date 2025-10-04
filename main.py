# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.17.3
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %%
import csv
from utils import clear
from constants import INVENTORY_FILE, INVENTORY_FIELDS, SALES_FILE, SALES_FIELDS


def main():
    clear.clear()
    with open(INVENTORY_FILE, 'r', encoding="utf-8") as inventory_file:
        inventory_reader = csv.DictReader(inventory_file, fieldnames=INVENTORY_FIELDS, delimiter=',')
        inventory = list(inventory_reader)
        print(inventory)

main()
