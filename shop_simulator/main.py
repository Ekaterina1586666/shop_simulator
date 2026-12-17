from product import Catalog
from cart import Cart
from sorters import bubble_sort, insertion_sort, quick_sort, merge_sort


def seed_catalog(catalog: Catalog) -> None:
    """Заполняет каталог стартовым набором товаров."""
    catalog.add_product("Ноутбук Pro 15", "Электроника", 85000.0, 1.85, "Мощный рабочий ноутбук")
    catalog.add_product("Кофе в зёрнах 1кг", "Продукты", 1450.0, 1.00, "100% арабика, средняя обжарка")
    catalog.add_product("Беспроводная мышь", "Электроника", 2300.0, 0.12, "Эргономичная оптическая мышь")
    catalog.add_product("Рюкзак городской", "Аксессуары", 4200.0, 0.75, "Влагозащитный, отделение 15.6 дюймов")
    catalog.add_product("Книга 'Алгоритмы'", "Книги", 1890.0, 0.65, "Классическое руководство по алгоритмам")
    catalog.add_product("Чай зелёный листовой", "Продукты", 650.0, 0.25, "Крупнолистовой чай без добавок")


def run_shop() -> None:
    catalog = Catalog()
    seed_catalog(catalog)
    cart = Cart()

    while True:
        print("\n================ СИМУЛЯТОР МАГАЗИНА ================")
        print("1. Показать каталог товаров")
        print("2. Добавить товар в каталог / Редактировать товар")
        print("3. Добавить товар из каталога в корзину")
        print("4. Удалить товар из корзины")
        print("5. Показать корзину")
        print("6. Отсортировать корзину (выбор алгоритма и критерия)")
        print("7. Рассчитать итоговую стоимость (со скидкой и налогом)")
        print("0. Выход")
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            catalog.display()

        elif choice == "2":
            sub = input("Введите '1' для добавления нового товара или '2' для редактирования: ").strip()
            if sub == "1":
                name = input("Название: ").strip()
                category = input("Категория: ").strip()
                price = float(input("Цена (руб.): ").strip())
                weight = float(input("Вес (кг): ").strip())
                desc = input("Описание: ").strip()
                new_p = catalog.add_product(name, category, price, weight, desc)
                print(f"Товар добавлен: {new_p}")
            elif sub == "2":
                catalog.display()
                pid = int(input("Введите ID товара для редактирования: ").strip())
                if not catalog.get_by_id(pid):
                    print("Товар с таким ID не найден.")
                    continue
                name = input("Новое название (Enter — оставить без изменений): ").strip() or None
                category = input("Новая категория (Enter — оставить): ").strip() or None
                price_in = input("Новая цена (Enter — оставить): ").strip()
                weight_in = input("Новый вес (Enter — оставить): ").strip()
                desc = input("Новое описание (Enter — оставить): ").strip() or None
                catalog.edit_product(
                    pid,
                    name=name,
                    category=category,
                    price=float(price_in) if price_in else None,
                    weight=float(weight_in) if weight_in else None,
                    description=desc,
                )
                print("Товар успешно обновлён.")

        elif choice == "3":
            catalog.display()
            pid = int(input("Введите ID товара для добавления в корзину: ").strip())
            product = catalog.get_by_id(pid)
            if product:
                cart.add_item(product)
                print(f"Товар '{product.name}' добавлен в корзину.")
            else:
                print("Товар не найден.")

        elif choice == "4":
            cart.display()
            if cart.items:
                idx = int(input("Введите номер позиции в корзине для удаления: ").strip())
                removed = cart.remove_item(idx)
                if removed:
                    print(f"Товар '{removed.name}' удалён из корзины.")
                else:
                    print("Некорректный номер позиции.")

        elif choice == "5":
            cart.display()

        elif choice == "6":
            if len(cart.items) < 2:
                print("Для сортировки добавьте в корзину хотя бы 2 товара.")
                continue

            print("\nВыберите алгоритм сортировки:")
            print("1. Пузырьковая сортировка (Bubble Sort)")
            print("2. Сортировка вставками (Insertion Sort)")
            print("3. Быстрая сортировка (Quick Sort)")
            print("4. Сортировка слиянием (Merge Sort)")
            alg_choice = input("Ваш выбор (1-4): ").strip()

            print("\nВыберите критерий сортировки:")
            print("1. По цене (price)")
            print("2. По весу (weight)")
            print("3. По категории (category)")
            crit_choice = input("Ваш выбор (1-3): ").strip()
            criterion_map = {"1": "price", "2": "weight", "3": "category"}
            criterion = criterion_map.get(crit_choice, "price")

            order_choice = input("Порядок: '1' — по возрастанию, '2' — по убыванию: ").strip()
            ascending = order_choice != "2"

            steps_choice = input("Показывать промежуточные этапы сортировки? (y/n): ").strip().lower()
            show_steps = steps_choice == "y"

            sorters_map = {
                "1": ("Bubble Sort", bubble_sort),
                "2": ("Insertion Sort", insertion_sort),
                "3": ("Quick Sort", quick_sort),
                "4": ("Merge Sort", merge_sort),
            }
            alg_name, sorter_fn = sorters_map.get(alg_choice, ("Quick Sort", quick_sort))

            print(f"\nЗапуск {alg_name} (критерий: {criterion}, {'возрастание' if ascending else 'убывание'})...")
            cart.items = sorter_fn(cart.items, criterion=criterion, ascending=ascending, show_steps=show_steps)
            print("Сортировка завершена!")
            cart.display()

        elif choice == "7":
            cart.display()
            if not cart.items:
                continue
            discount = float(input("Введите размер скидки в % (например, 10, или 0 если без скидки): ").strip() or 0)
            tax = float(input("Введите ставку налога/НДС в % (например, 20, или 0 если без налога): ").strip() or 0)
            totals = cart.calculate_final_price(discount_percent=discount, tax_percent=tax)
            print("\n--- ИТОГОВЫЙ РАСЧЁТ ---")
            print(f"Сумма без скидки: {totals['subtotal']:.2f} руб.")
            print(f"Скидка ({discount}%):   -{totals['discount_amount']:.2f} руб.")
            print(f"Налог ({tax}%):      +{totals['tax_amount']:.2f} руб.")
            print(f"К ОПЛАТЕ:         {totals['final_total']:.2f} руб.")

        elif choice == "0":
            print("Выход из симулятора магазина.")
            break
        else:
            print("Неизвестная команда, попробуйте снова.")


if __name__ == "__main__":
    run_shop()
