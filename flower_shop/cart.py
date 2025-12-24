# cart.py
# Модуль корзины для системы "Цветочный магазин"


class Cart:
    def __init__(self, db):
        self._items = []  # Список элементов корзины
        self.db = db  # Ссылка на базу данных

    # ВСПОМОГАТЕЛЬНЫЕ МЕТОДЫ

    def _find_item(self, product_name):
        """Поиск товара в корзине по названию."""
        for item in self._items:
            if item["product"]["name"].lower() == product_name.lower():
                return item
        return None

    def _show_products(self, products):
        """Вывод каталога товаров (спуск метода)."""
        print("\n=== КАТАЛОГ ТОВАРОВ ===")
        for i, product in enumerate(products, 1):
            print(
                f"{i}. {product['name']} — "
                f"{product['price']} руб. "
                f"(в наличии: {product['stock']})"
            )

    # ОСНОВНАЯ ЛОГИКА КОРЗИНЫ

    def add_to_cart(self):
        """Добавляет товар в корзину."""
        products = self.db.get_products()
        self._show_products(products)

        try:
            index = int(input("\nВведите номер товара для добавления: "))
            if not 1 <= index <= len(products):
                print("Ошибка: Неверный номер товара.")
                return
        except ValueError:
            print("Ошибка: Введите корректное число.")
            return

        product = products[index - 1]

        try:
            qty = int(input(
                f"Введите, сколько '{product['name']}' добавить в корзину: "
            ))
        except ValueError:
            print("Ошибка: Введите корректное число.")
            return

        if qty <= 0 or qty > product["stock"]:
            print("Ошибка: Введено недопустимое количество товара.")
            return

        item = self._find_item(product["name"])
        if item:
            item["quantity"] += qty
        else:
            self._items.append({"product": product, "quantity": qty})

        product["stock"] -= qty
        print(f"{product['name']} ({qty} шт.) добавлен(ы) в корзину.")

    def calculate_total(self):
        """Подсчёт общей стоимости корзины (подъём метода)."""
        return sum(
            item["product"]["price"] * item["quantity"]
            for item in self._items
        )

    def view_cart(self):
        """Показывает содержимое корзины."""
        if not self._items:
            print("\nВаша корзина пуста.")
            return

        print("\n=== ВАША КОРЗИНА ===")
        for i, item in enumerate(self._items, 1):
            product = item["product"]
            subtotal = product["price"] * item["quantity"]
            print(
                f"{i}. {product['name']} — "
                f"{product['price']} руб. x "
                f"{item['quantity']} = {subtotal} руб."
            )

        total = self.calculate_total()
        print(f"----------------------\nИтого: {total} руб.\n")

    def remove_from_cart(self):
        """Удаляет товар из корзины."""
        if not self._items:
            print("\nВаша корзина пуста.")
            return

        self.view_cart()

        try:
            index = int(input("Введите номер товара для удаления: "))
            if not 1 <= index <= len(self._items):
                print("Ошибка: Неверный номер товара.")
                return
        except ValueError:
            print("Ошибка: Введите корректное число.")
            return

        removed_item = self._items.pop(index - 1)
        removed_item["product"]["stock"] += removed_item["quantity"]

        print(
            f"Товар '{removed_item['product']['name']}' "
            f"удалён из корзины."
        )
