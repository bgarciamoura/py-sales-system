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
from typing import Dict, List, Optional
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

# ============================================================================
# UI Helper Functions
# ============================================================================

def clear() -> None:
    """Limpa a tela do terminal."""
    os.system("cls" if os.name == "nt" else "clear")

def printLine(char: str = '-', length: int = 50) -> None:
    """Imprime uma linha de caracteres."""
    print(char * length)

def alignText(text: str, length: int = 48, align: str = 'left') -> str:
    """Alinha texto dentro de uma caixa com bordas."""
    if align == 'left':
        return f"|{text.ljust(length)}|"
    elif align == 'right':
        return f"|{text.rjust(length)}|"
    elif align == 'center':
        return f"|{text.center(length)}|"
    else:
        return text

def pause() -> None:
    """Pausa a execução esperando o usuário pressionar Enter."""
    input("Pressione Enter para continuar...")

# ============================================================================
# CSV Helper Functions
# ============================================================================

def ensure_file_exists(file_path: str, fields: List[str]) -> None:
    """Garante que o arquivo CSV existe com o header correto."""
    if not os.path.exists(file_path):
        with open(file_path, 'w', newline='', encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields, delimiter=',')
            writer.writeheader()

def read_csv_file(file_path: str, fields: List[str]) -> List[Dict[str, str]]:
    """Lê um arquivo CSV e retorna uma lista de dicionários."""
    try:
        ensure_file_exists(file_path, fields)
        with open(file_path, 'r', encoding="utf-8") as f:
            reader = csv.DictReader(f, fieldnames=fields, delimiter=',')
            next(reader, None)  # Skip header
            return list(reader)
    except Exception as e:
        print(f"Erro ao ler arquivo {file_path}: {e}")
        return []

def write_csv_file(file_path: str, fields: List[str], data: List[Dict[str, str]]) -> bool:
    """Escreve dados em um arquivo CSV."""
    try:
        with open(file_path, 'w', newline='', encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields, delimiter=',')
            writer.writeheader()
            writer.writerows(data)
        return True
    except Exception as e:
        print(f"Erro ao escrever no arquivo {file_path}: {e}")
        return False

def append_csv_file(file_path: str, fields: List[str], data: Dict[str, str]) -> bool:
    """Adiciona uma linha em um arquivo CSV."""
    try:
        ensure_file_exists(file_path, fields)
        with open(file_path, 'a', newline='', encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields, delimiter=',')
            writer.writerow(data)
        return True
    except Exception as e:
        print(f"Erro ao adicionar dados no arquivo {file_path}: {e}")
        return False

def get_next_id(file_path: str, fields: List[str], id_field: str) -> int:
    """Retorna o próximo ID disponível para um arquivo CSV."""
    data = read_csv_file(file_path, fields)
    if not data:
        return 1
    try:
        max_id = max(int(row[id_field]) for row in data if row[id_field].isdigit())
        return max_id + 1
    except (ValueError, KeyError):
        return len(data) + 1

# ============================================================================
# Validation Functions
# ============================================================================

def validate_positive_int(value: str, field_name: str) -> Optional[int]:
    """Valida se o valor é um inteiro positivo."""
    try:
        num = int(value)
        if num <= 0:
            print(f"Erro: {field_name} deve ser um número positivo.")
            return None
        return num
    except ValueError:
        print(f"Erro: {field_name} deve ser um número inteiro válido.")
        return None

def validate_positive_float(value: str, field_name: str) -> Optional[float]:
    """Valida se o valor é um float positivo."""
    try:
        num = float(value)
        if num <= 0:
            print(f"Erro: {field_name} deve ser um número positivo.")
            return None
        return num
    except ValueError:
        print(f"Erro: {field_name} deve ser um número válido.")
        return None

def validate_non_empty(value: str, field_name: str) -> bool:
    """Valida se o valor não está vazio."""
    if not value.strip():
        print(f"Erro: {field_name} não pode estar vazio.")
        return False
    return True

def check_product_exists(item_id: str) -> bool:
    """Verifica se um produto existe no inventário."""
    inventory = read_csv_file(INVENTORY_FILE, INVENTORY_FIELDS)
    return any(product['item_id'] == item_id for product in inventory)

def check_id_unique(item_id: str) -> bool:
    """Verifica se um ID de produto é único."""
    return not check_product_exists(item_id)

def find_product_by_id(item_id: str) -> Optional[Dict[str, str]]:
    """Busca um produto pelo ID."""
    inventory = read_csv_file(INVENTORY_FILE, INVENTORY_FIELDS)
    for product in inventory:
        if product['item_id'] == item_id:
            return product
    return None

# ============================================================================
# Product Management Functions
# ============================================================================

def listProducts() -> None:
    """Lista todos os produtos do inventário."""
    inventory = read_csv_file(INVENTORY_FILE, INVENTORY_FIELDS)
    printLine()
    print(alignText("Lista de Produtos", align='center'))
    printLine()
    if not inventory:
        print(alignText("Nenhum produto cadastrado."))
    else:
        for product in inventory:
            print(alignText(f"ID: {product['item_id']} | Nome: {product['item_name']} | Preço: {product['price']} | Quantidade: {product['quantity']}"))
    printLine()
    pause()

def addProduct() -> None:
    """Adiciona um novo produto ao inventário com validação."""
    print("Adicionar Produto")

    item_id = input("ID do Produto: ")
    if not validate_non_empty(item_id, "ID do Produto"):
        pause()
        return

    if not check_id_unique(item_id):
        print(f"Erro: Produto com ID '{item_id}' já existe.")
        pause()
        return

    item_name = input("Nome do Produto: ")
    if not validate_non_empty(item_name, "Nome do Produto"):
        pause()
        return

    quantity_str = input("Quantidade: ")
    quantity = validate_positive_int(quantity_str, "Quantidade")
    if quantity is None:
        pause()
        return

    price_str = input("Preço: ")
    price = validate_positive_float(price_str, "Preço")
    if price is None:
        pause()
        return

    success = append_csv_file(INVENTORY_FILE, INVENTORY_FIELDS, {
        'item_id': item_id,
        'item_name': item_name,
        'quantity': str(quantity),
        'price': str(price)
    })

    if success:
        print("Produto adicionado com sucesso!")
    pause()

def updateProduct() -> None:
    """Atualiza um produto existente no inventário com validação."""
    print("Atualizar Produto")
    item_id = input("ID do Produto a ser atualizado: ")

    inventory = read_csv_file(INVENTORY_FILE, INVENTORY_FIELDS)
    updated = False

    for product in inventory:
        if product['item_id'] == item_id:
            print(f"Produto encontrado: {product}")

            new_name = input(f"Novo Nome ({product['item_name']}): ")
            if new_name and validate_non_empty(new_name, "Nome do Produto"):
                product['item_name'] = new_name

            new_quantity = input(f"Nova Quantidade ({product['quantity']}): ")
            if new_quantity:
                quantity = validate_positive_int(new_quantity, "Quantidade")
                if quantity is not None:
                    product['quantity'] = str(quantity)

            new_price = input(f"Novo Preço ({product['price']}): ")
            if new_price:
                price = validate_positive_float(new_price, "Preço")
                if price is not None:
                    product['price'] = str(price)

            updated = True
            break

    if updated:
        if write_csv_file(INVENTORY_FILE, INVENTORY_FIELDS, inventory):
            print("Produto atualizado com sucesso!")
    else:
        print("Produto não encontrado.")
    pause()

def deleteProduct() -> None:
    """Deleta um produto do inventário."""
    print("Deletar Produto")
    item_id = input("ID do Produto a ser deletado: ")

    inventory = read_csv_file(INVENTORY_FILE, INVENTORY_FIELDS)
    deleted = False
    new_inventory = []

    for product in inventory:
        if product['item_id'] == item_id:
            print(f"Produto encontrado e deletado: {product}")
            deleted = True
        else:
            new_inventory.append(product)

    if deleted:
        if write_csv_file(INVENTORY_FILE, INVENTORY_FIELDS, new_inventory):
            print("Produto deletado com sucesso!")
    else:
        print("Produto não encontrado.")
    pause()

# ============================================================================
# Sales Management Functions
# ============================================================================

def saleProduct() -> None:
    """Registra uma venda com validação de estoque."""
    print("Vender Produto")
    item_id = input("ID do Produto a ser vendido: ")

    if not check_product_exists(item_id):
        print("Produto não encontrado.")
        pause()
        return

    quantity_str = input("Quantidade a ser vendida: ")
    quantity_sold = validate_positive_int(quantity_str, "Quantidade")
    if quantity_sold is None:
        pause()
        return

    sale_date = date.today().strftime("%Y-%m-%d")

    inventory = read_csv_file(INVENTORY_FILE, INVENTORY_FIELDS)
    product_found = False
    sufficient_stock = False

    for product in inventory:
        if product['item_id'] == item_id:
            product_found = True
            current_stock = int(product['quantity'])
            if current_stock >= quantity_sold:
                sufficient_stock = True
                product['quantity'] = str(current_stock - quantity_sold)
            else:
                print(f"Estoque insuficiente. Disponível: {current_stock}, Solicitado: {quantity_sold}")
            break

    if product_found and sufficient_stock:
        # Atualiza inventário
        if not write_csv_file(INVENTORY_FILE, INVENTORY_FIELDS, inventory):
            pause()
            return

        # Registra venda com ID correto
        new_sale_id = get_next_id(SALES_FILE, SALES_FIELDS, 'sale_id')
        success = append_csv_file(SALES_FILE, SALES_FIELDS, {
            'sale_id': str(new_sale_id),
            'item_id': item_id,
            'quantity_sold': str(quantity_sold),
            'sale_date': sale_date
        })

        if success:
            print("Venda realizada com sucesso!")

    pause()

def updateSale() -> None:
    """Atualiza uma venda existente com validação."""
    print("Atualizar Venda")
    sale_id = input("ID da Venda a ser atualizada: ")

    sales = read_csv_file(SALES_FILE, SALES_FIELDS)
    updated = False

    for sale in sales:
        if sale['sale_id'] == sale_id:
            print(f"Venda encontrada: {sale}")

            new_item_id = input(f"Novo ID do Produto ({sale['item_id']}): ")
            if new_item_id:
                if check_product_exists(new_item_id):
                    sale['item_id'] = new_item_id
                else:
                    print(f"Produto com ID '{new_item_id}' não existe.")

            new_quantity = input(f"Nova Quantidade Vendida ({sale['quantity_sold']}): ")
            if new_quantity:
                quantity = validate_positive_int(new_quantity, "Quantidade Vendida")
                if quantity is not None:
                    sale['quantity_sold'] = str(quantity)

            new_date = input(f"Nova Data da Venda ({sale['sale_date']}): ")
            if new_date and validate_non_empty(new_date, "Data da Venda"):
                sale['sale_date'] = new_date

            updated = True
            break

    if updated:
        if write_csv_file(SALES_FILE, SALES_FIELDS, sales):
            print("Venda atualizada com sucesso!")
    else:
        print("Venda não encontrada.")
    pause()

def deleteSale() -> None:
    """Deleta uma venda do sistema."""
    print("Deletar Venda")
    sale_id = input("ID da Venda a ser deletada: ")

    sales = read_csv_file(SALES_FILE, SALES_FIELDS)
    deleted = False
    new_sales = []

    for sale in sales:
        if sale['sale_id'] == sale_id:
            print(f"Venda encontrada e deletada: {sale}")
            deleted = True
        else:
            new_sales.append(sale)

    if deleted:
        if write_csv_file(SALES_FILE, SALES_FIELDS, new_sales):
            print("Venda deletada com sucesso!")
    else:
        print("Venda não encontrada.")
    pause()

def viewSales() -> None:
    """Exibe todas as vendas registradas."""
    print("Ver Vendas")
    sales = read_csv_file(SALES_FILE, SALES_FIELDS)
    printLine()
    print(alignText("Lista de Vendas", align='center'))
    printLine()
    if not sales:
        print(alignText("Nenhuma venda registrada."))
    else:
        for sale in sales:
            print(alignText(f"ID Venda: {sale['sale_id']} | ID Produto: {sale['item_id']} | Quantidade Vendida: {sale['quantity_sold']} | Data da Venda: {sale['sale_date']}"))
    printLine()
    pause()

# ============================================================================
# Report Functions
# ============================================================================

def mostSoldProduct() -> None:
    """Identifica e exibe o produto mais vendido."""
    print("Produto Mais Vendido")
    sales_count: Dict[str, int] = {}

    sales = read_csv_file(SALES_FILE, SALES_FIELDS)

    for sale in sales:
        item_id = sale['item_id']
        try:
            quantity_sold = int(sale['quantity_sold'])
            sales_count[item_id] = sales_count.get(item_id, 0) + quantity_sold
        except ValueError:
            continue

    if sales_count:
        most_sold_item_id = max(sales_count.items(), key=lambda kv: kv[1])[0]
        most_sold_quantity = sales_count[most_sold_item_id]

        # Busca informações do produto
        product = find_product_by_id(most_sold_item_id)
        if product:
            print(f"O produto mais vendido é '{product['item_name']}' (ID: {most_sold_item_id}) com {most_sold_quantity} unidades vendidas.")
        else:
            print(f"O produto mais vendido é o ID {most_sold_item_id} com {most_sold_quantity} unidades vendidas.")
    else:
        print("Nenhuma venda registrada.")
    pause()

# ============================================================================
# Menu Functions
# ============================================================================

def handleMenuOption(option: MenuOptions) -> None:
    """Executa a ação correspondente à opção do menu selecionada."""
    if option == MenuOptions.SELL:
        saleProduct()
    elif option == MenuOptions.UPDATE_SALE:
        updateSale()
    elif option == MenuOptions.DELETE_SALE:
        deleteSale()
    elif option == MenuOptions.VIEW_SALES:
        viewSales()
    elif option == MenuOptions.ADD_PRODUCT:
        addProduct()
    elif option == MenuOptions.UPDATE_PRODUCT:
        updateProduct()
    elif option == MenuOptions.DELETE_PRODUCT:
        deleteProduct()
    elif option == MenuOptions.INVENTORY_REPORT:
        listProducts()
    elif option == MenuOptions.MOST_SOLD:
        mostSoldProduct()
    elif option == MenuOptions.EXIT:
        print("Saindo do sistema. Até logo!")
        exit()

def drawMenu() -> None:
    """Desenha o menu principal e processa a escolha do usuário."""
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
        pause()

def main() -> None:
    """Função principal que executa o loop do sistema."""
    # Inicializa os arquivos CSV se não existirem
    ensure_file_exists(INVENTORY_FILE, INVENTORY_FIELDS)
    ensure_file_exists(SALES_FILE, SALES_FIELDS)

    while True:
        clear()
        printLine()
        print(alignText("Sistema de Gerenciamento de Estoque", align='center'))
        printLine()
        drawMenu()

# ============================================================================
# Entry Point
# ============================================================================

if __name__ == "__main__":
    main()

