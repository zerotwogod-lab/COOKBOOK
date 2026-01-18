
def load_cook_book(file_path: str) -> dict:
    cook_book = {}

    with open(file_path, encoding='utf-8') as file:
        while True:
            dish_name = file.readline().strip()
            if not dish_name:
                break

            ingredients_count = int(file.readline().strip())
            ingredients = []

            for _ in range(ingredients_count):
                name, quantity, measure = file.readline().strip().split(" | ")
                ingredients.append({
                    'ingredient_name': name,
                    'quantity': int(quantity),
                    'measure': measure
                })

            cook_book[dish_name] = ingredients
            file.readline()  # пустая строка

    return cook_book


def get_shop_list_by_dishes(dishes: list, person_count: int, cook_book: dict) -> dict:
    shop_list = {}

    for dish in dishes:
        if dish not in cook_book:
            print(f"Блюдо '{dish}' отсутствует в книге рецептов")
            continue

        for ingredient in cook_book[dish]:
            name = ingredient['ingredient_name']
            quantity = ingredient['quantity'] * person_count
            measure = ingredient['measure']

            if name not in shop_list:
                shop_list[name] = {'measure': measure, 'quantity': quantity}
            else:
                shop_list[name]['quantity'] += quantity

    return shop_list


if __name__ == "__main__":
    cook_book = load_cook_book("recipes.txt")

    result = get_shop_list_by_dishes(
        ['Запеченный картофель', 'Омлет'],
        2,
        cook_book
    )

    print(result)
