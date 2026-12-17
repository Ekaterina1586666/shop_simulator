from product import Product


class Cart:
    """Класс для управления корзиной покупок."""

    def __init__(self):
        self.items: list[Product] = []

    def add_item(self, product: Product) -> None:
        """Добавляет товар из каталога в корзину."""
        self.items.append(product)

    def remove_item(self, index: int) -> Product | None:
        """Удаляет товар из корзины по порядковому номеру (начиная с 1)."""
        if 1 <= index <= len(self.items):
            return self.items.pop(index - 1)
        return None

    def get_subtotal(self) -> float:
        """Подсчитывает базовую стоимость всех товаров в корзине."""
        return sum(item.price for item in self.items)

    def get_total_weight(self) -> float:
        """Подсчитывает общий вес товаров в корзине."""
        return sum(item.weight for item in self.items)

    def calculate_final_price(self, discount_percent: float = 0.0, tax_percent: float = 0.0) -> dict:
        """Рассчитывает итоговую стоимость с учётом скидки и налога."""
        subtotal = self.get_subtotal()
        discount_amount = subtotal * (discount_percent / 100.0)
        after_discount = subtotal - discount_amount
        tax_amount = after_discount * (tax_percent / 100.0)
        final_total = after_discount + tax_amount

        return {
            "subtotal": subtotal,
            "discount_amount": discount_amount,
            "tax_amount": tax_amount,
            "final_total": final_total,
        }

    def display(self) -> None:
        """Отображает текущее содержимое корзины с характеристиками."""
        if not self.items:
            print("\nКорзина пуста.")
            return
        print("\n--- ТЕКУЩАЯ КОРЗИНА ---")
        for idx, item in enumerate(self.items, start=1):
            print(
                f"{idx}. {item.name} | Категория: {item.category} | "
                f"Цена: {item.price:.2f} руб. | Вес: {item.weight:.2f} кг"
            )
        print(f"Итого позиций: {len(self.items)} | Общий вес: {self.get_total_weight():.2f} кг | Сумма: {self.get_subtotal():.2f} руб.")
