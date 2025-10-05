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
import csv, os
from typing import Dict
from constants import INVENTORY_FILE, INVENTORY_FIELDS, SALES_FILE, SALES_FIELDS
from enum import Enum
from datetime import date

class MenuOptions(Enum):
    SELL = 'Vender Produto'
    UPDATE_SALE = 'Atualizar Venda'
    DELETE_SALE = 'Deletar Venda'
    VIEW_SALES = 'Ver Vendas'
    ADD_PRODUCT = 'Adicionar Produto'
    UPDATE_PRODUCT = 'Atualizar Produto'
    DELETE_PRODUCT = 'Deletar Produto'
    INVENTORY_REPORT = 'Relatório de Inventário'
    MOST_SOLD = 'Produto Mais Vendido'
    EXIT = 'Sair'

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def printLine(char='-', length=50):
    print(char * length)

def alignText(text, length=48, align='left'):
    if align == 'left':
        return f"|{text.ljust(length)}|"
    elif align == 'right':
        return f"|{text.rjust(length)}|"
    elif align == 'center':
        return f"|{text.center(length)}|"
    else:
        return text

def listProducts():
    with open(INVENTORY_FILE, 'r', encoding="utf-8") as inventory_file:
        inventory_reader = csv.DictReader(inventory_file, fieldnames=INVENTORY_FIELDS, delimiter=',')
        next(inventory_reader, None)  # Skip header
        inventory = list(inventory_reader)
        printLine()
        print(alignText("Lista de Produtos", align='center'))
        printLine()
        for product in inventory:
            print(alignText(f"ID: {product['item_id']} | Nome: {product['item_name']} | Preço: {product['price']} | Quantidade: {product['quantity']}"))
        printLine()
    input("Pressione Enter para continuar...")

def addProduct():
    print("Adicionar Produto")
    item_id = input("ID do Produto: ")
    item_name = input("Nome do Produto: ")
    quantity = input("Quantidade: ")
    price = input("Preço: ")
    
    with open(INVENTORY_FILE, 'a', newline='', encoding="utf-8") as inventory_file:
        inventory_writer = csv.DictWriter(inventory_file, fieldnames=INVENTORY_FIELDS, delimiter=',')
        inventory_writer.writerow({
            'item_id': item_id,
            'item_name': item_name,
            'quantity': quantity,
            'price': price
        })
    print("Produto adicionado com sucesso!")
    input("Pressione Enter para continuar...")

def updateProduct():
    print("Atualizar Produto")
    item_id = input("ID do Produto a ser atualizado: ")
    updated = False
    inventory = []
    
    with open(INVENTORY_FILE, 'r', encoding="utf-8") as inventory_file:
        inventory_reader = csv.DictReader(inventory_file, fieldnames=INVENTORY_FIELDS, delimiter=',')
        next(inventory_reader, None)  # Skip header
        for product in inventory_reader:
            if product['item_id'] == item_id:
                print(f"Produto encontrado: {product}")
                product['item_name'] = input(f"Novo Nome ({product['item_name']}): ") or product['item_name']
                product['quantity'] = input(f"Nova Quantidade ({product['quantity']}): ") or product['quantity']
                product['price'] = input(f"Novo Preço ({product['price']}): ") or product['price']
                updated = True
            inventory.append(product)
    
    if updated:
        with open(INVENTORY_FILE, 'w', newline='', encoding="utf-8") as inventory_file:
            inventory_writer = csv.DictWriter(inventory_file, fieldnames=INVENTORY_FIELDS, delimiter=',')
            inventory_writer.writeheader()
            inventory_writer.writerows(inventory)
        print("Produto atualizado com sucesso!")
    else:
        print("Produto não encontrado.")
    input("Pressione Enter para continuar...")

def deleteProduct():
    print("Deletar Produto")
    item_id = input("ID do Produto a ser deletado: ")
    deleted = False
    inventory = []
    
    with open(INVENTORY_FILE, 'r', encoding="utf-8") as inventory_file:
        inventory_reader = csv.DictReader(inventory_file, fieldnames=INVENTORY_FIELDS, delimiter=',')
        next(inventory_reader, None)  # Skip header
        for product in inventory_reader:
            if product['item_id'] == item_id:
                print(f"Produto encontrado e deletado: {product}")
                deleted = True
                continue
            inventory.append(product)
    
    if deleted:
        with open(INVENTORY_FILE, 'w', newline='', encoding="utf-8") as inventory_file:
            inventory_writer = csv.DictWriter(inventory_file, fieldnames=INVENTORY_FIELDS, delimiter=',')
            inventory_writer.writeheader()
            inventory_writer.writerows(inventory)
        print("Produto deletado com sucesso!")
    else:
        print("Produto não encontrado.")
    input("Pressione Enter para continuar...")

def saleProduct():
    print("Vender Produto")
    item_id = input("ID do Produto a ser vendido: ")
    quantity_sold = int(input("Quantidade a ser vendida: "))
    sale_date = date.today().strftime("%Y-%m-%d")
    
    inventory = []
    product_found = False
    sufficient_stock = False
    
    with open(INVENTORY_FILE, 'r', encoding="utf-8") as inventory_file:
        inventory_reader = csv.DictReader(inventory_file, fieldnames=INVENTORY_FIELDS, delimiter=',')
        next(inventory_reader, None)  # Skip header
        for product in inventory_reader:
            if product['item_id'] == item_id:
                product_found = True
                if int(product['quantity']) >= quantity_sold:
                    sufficient_stock = True
                    product['quantity'] = str(int(product['quantity']) - quantity_sold)
                else:
                    print("Estoque insuficiente.")
            inventory.append(product)
    
    if product_found and sufficient_stock:
        with open(INVENTORY_FILE, 'w', newline='', encoding="utf-8") as inventory_file:
            inventory_writer = csv.DictWriter(inventory_file, fieldnames=INVENTORY_FIELDS, delimiter=',')
            inventory_writer.writeheader()
            inventory_writer.writerows(inventory)
        
        with open(SALES_FILE, 'a', newline='', encoding="utf-8") as sales_file:
            sales_writer = csv.DictWriter(sales_file, fieldnames=SALES_FIELDS, delimiter=',')
            new_sale_id = sum(1 for _ in open(SALES_FILE))
            sales_writer.writerow({
                'sale_id': new_sale_id,   
                'item_id': item_id,
                'quantity_sold': quantity_sold,
                'sale_date': sale_date
            })
        print("Venda realizada com sucesso!")
    elif not product_found:
        print("Produto não encontrado.")
    input("Pressione Enter para continuar...")

def updateSale():
    print("Atualizar Venda")
    sale_id = input("ID da Venda a ser atualizada: ")
    updated = False
    sales = []
    
    with open(SALES_FILE, 'r', encoding="utf-8") as sales_file:
        sales_reader = csv.DictReader(sales_file, fieldnames=SALES_FIELDS, delimiter=',')
        next(sales_reader, None)  # Skip header
        for sale in sales_reader:
            if sale['sale_id'] == sale_id:
                print(f"Venda encontrada: {sale}")
                sale['item_id'] = input(f"Novo ID do Produto ({sale['item_id']}): ") or sale['item_id']
                sale['quantity_sold'] = input(f"Nova Quantidade Vendida ({sale['quantity_sold']}): ") or sale['quantity_sold']
                sale['sale_date'] = input(f"Nova Data da Venda ({sale['sale_date']}): ") or sale['sale_date']
                updated = True
            sales.append(sale)
    
    if updated:
        with open(SALES_FILE, 'w', newline='', encoding="utf-8") as sales_file:
            sales_writer = csv.DictWriter(sales_file, fieldnames=SALES_FIELDS, delimiter=',')
            sales_writer.writeheader()
            sales_writer.writerows(sales)
        print("Venda atualizada com sucesso!")
    else:
        print("Venda não encontrada.")
    input("Pressione Enter para continuar...")

def deleteSale():
    print("Deletar Venda")
    sale_id = input("ID da Venda a ser deletada: ")
    deleted = False
    sales = []
    
    with open(SALES_FILE, 'r', encoding="utf-8") as sales_file:
        sales_reader = csv.DictReader(sales_file, fieldnames=SALES_FIELDS, delimiter=',')
        next(sales_reader, None)  # Skip header
        for sale in sales_reader:
            if sale['sale_id'] == sale_id:
                print(f"Venda encontrada e deletada: {sale}")
                deleted = True
                continue
            sales.append(sale)
    
    if deleted:
        with open(SALES_FILE, 'w', newline='', encoding="utf-8") as sales_file:
            sales_writer = csv.DictWriter(sales_file, fieldnames=SALES_FIELDS, delimiter=',')
            sales_writer.writeheader()
            sales_writer.writerows(sales)
        print("Venda deletada com sucesso!")
    else:
        print("Venda não encontrada.")
    input("Pressione Enter para continuar...")

def viewSales():
    print("Ver Vendas")
    with open(SALES_FILE, 'r', encoding="utf-8") as sales_file:
        sales_reader = csv.DictReader(sales_file, fieldnames=SALES_FIELDS, delimiter=',')
        next(sales_reader, None)  # Skip header
        sales = list(sales_reader)
        printLine()
        print(alignText("Lista de Vendas", align='center'))
        printLine()
        for sale in sales:
            print(alignText(f"ID Venda: {sale['sale_id']} | ID Produto: {sale['item_id']} | Quantidade Vendida: {sale['quantity_sold']} | Data da Venda: {sale['sale_date']}"))
        printLine()
    input("Pressione Enter para continuar...")

def mostSoldProduct():
    print("Produto Mais Vendido")
    sales_count: Dict[str, int] = {}
    
    with open(SALES_FILE, 'r', encoding="utf-8") as sales_file:
        sales_reader = csv.DictReader(sales_file, fieldnames=SALES_FIELDS, delimiter=',')
        next(sales_reader, None)  # Skip header
        for sale in sales_reader:
            item_id = sale['item_id']
            quantity_sold = int(sale['quantity_sold'])
            if item_id in sales_count:
                sales_count[item_id] += quantity_sold
            else:
                sales_count[item_id] = quantity_sold
    
    if sales_count:
        most_sold_item = max(sales_count.items(), key=lambda kv: kv[1])[0]
        print(f"O produto mais vendido é o ID {most_sold_item} com {sales_count[most_sold_item]} unidades vendidas.")
    else:
        print("Nenhuma venda registrada.")
    input("Pressione Enter para continuar...")

def handleMenuOption(option):
    if option == MenuOptions.SELL:
        print("Vender Produto selecionado.")
        saleProduct()
    elif option == MenuOptions.UPDATE_SALE:
        print("Atualizar Venda selecionado.")
        updateSale()
    elif option == MenuOptions.DELETE_SALE:
        print("Deletar Venda selecionado.")
        deleteSale()
    elif option == MenuOptions.VIEW_SALES:
        print("Relatório de vendas.")
        viewSales()
    elif option == MenuOptions.ADD_PRODUCT:
        print("Adicionar Produto selecionado.")
        addProduct()
    elif option == MenuOptions.UPDATE_PRODUCT:
        print("Atualizar Produto selecionado.")
        updateProduct()
    elif option == MenuOptions.DELETE_PRODUCT:
        print("Deletar Produto selecionado.")
        deleteProduct()
    elif option == MenuOptions.INVENTORY_REPORT:
        print("Relatório de Inventário selecionado.")
        listProducts()
    elif option == MenuOptions.MOST_SOLD:
        print("Produto Mais Vendido selecionado.")
        mostSoldProduct()
    elif option == MenuOptions.EXIT:
        print("Saindo do sistema. Até logo!")
        exit()
    input("Pressione Enter para continuar...")

def drawMenu():
    print(alignText("Menu", align='center'))
    printLine()
    for idx, option in enumerate(MenuOptions, start=1):
        print(alignText(f"{idx}. {option.value}"))
    printLine()
    choice = input("Escolha uma opção: ")
    if choice.isdigit() and 1 <= int(choice) <= len(MenuOptions):
        selected_option = list(MenuOptions)[int(choice) - 1]
        handleMenuOption(selected_option)
    else:
        print("Opção inválida. Tente novamente.")
        input("Pressione Enter para continuar...")

def main():
    while True:
        clear()
        printLine()
        print(alignText("Inventory Management System", align='center'))
        printLine()
        drawMenu()
        # with open(INVENTORY_FILE, 'r', encoding="utf-8") as inventory_file:
        #     inventory_reader = csv.DictReader(inventory_file, fieldnames=INVENTORY_FIELDS, delimiter=',')
        #     inventory = list(inventory_reader)
        #     print(inventory)
        
main()

