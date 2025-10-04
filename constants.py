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

INVENTORY_FILE = 'DATABASE/INVENTORY.csv'
INVENTORY_FIELDS = ['item_id', 'item_name', 'quantity', 'price']
SALES_FILE = "DATABASE/SALES.csv"
SALES_FIELDS = ['sale_id', 'item_id', 'quantity_sold', 'sale_date']
