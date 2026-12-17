class Product:
    """Класс для представления товара в магазине."""

    def __init__(self, product_id: int, name: str, category: str, price: float, weight: float, description: str = ""):
        self.id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.weight = weight
        self.description = description

    def __str__(self) -> str:
        return (
            f"[{self.id}] {self.name} | Категория: {self.category} | "
            f"Цена: {self.price:.2f} руб. | Вес: {self.weight:.2f} кг | {self.description}"
        )


class Catalog:
    """Класс для управления каталогом товаров."""

    def __init__(self):
        self.products: list[Product] = []
        self._next_id = 1

    def add_product(self, name: str, category: str, price: float, weight: float, description: str = "") -> Product:
        """Добавляет новый товар в каталог."""
        product = Product(self._next_id, name, category, price, weight, description)
        self.products.append(product)
        self._next_id += 1
        return product

    def edit_product(
        self,
        product_id: int,
        name: str = None,
        category: str = None,
        price: float = None,
        weight: float = None,
        description: str = None,
    ) -> bool:
        """Редактирует характеристики существующего товара по ID."""
        product = self.get_by_id(product_id)
        if not product:
            return False
        if name is not None:
            product.name = name
        if category is not None:
            product.category = category
        if price is not None:
            product.price = price
        if weight is not None:
            product.weight = weight
        if description is not None:
            product.description = description
        return True

    def delete_product(self, product_id: int) -> bool:
        """Удаляет товар из каталога по ID."""
        product = self.get_by_id(product_id)
        if not product:
            return False
        self.products.remove(product)
        return True

    def get_by_id(self, product_id: int) -> Product | None:
        """Ищет товар в каталоге по ID."""
        for product in self.products:
            if product.id == product_id:
                return product
        return None

    def display(self) -> None:
        """Выводит весь каталог товаров."""
        if not self.products:
            print("Каталог пуст.")
            return
        print("\n--- КАТАЛОГ ТОВАРОВ ---")
        for product in self.products:
            print(product)
