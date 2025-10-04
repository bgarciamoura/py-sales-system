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
from enum import Enum
from utils.printutils import alignTextLeft

class menuOptionsEnum(Enum):
    INCLUDE_SALE = "Incluir venda"
    CHANGE_SALE = "Alterar venda"
    REMOVE_SALE = "Remover venda"
    SALES_REPORT = "Relatório de venda"
    TOTAL_SALES = "Total de vendas"
    AVERAGE_SALE_VALUE = "Valor médio das vendas"
    BEST_SELLING_PRODUCT = "Produto mais vendido"
    SAIR = "Sair"

def printMenu():
    for i, menuItems in enumerate(menuOptionsEnum, start=1):
        print((alignTextLeft(f"{i} - {menuItems.value}")))
