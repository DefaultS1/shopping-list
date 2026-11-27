def add_item(shopping_list, item):
    shopping_list.append(item)
    print(f"Додано: {item}")

def show_list(shopping_list):
    print("Ваш список:", shopping_list)

if __name__ == "__main__":
    my_list = []
    add_item(my_list, "Яблука")
    add_item(my_list, "Молоко")
    add_item(my_list, "Банан")
    show_list(my_list)
