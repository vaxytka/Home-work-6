import colorama
import inspect


def inspect_library(module):
    print(f"--- Інтроспекція модуля: {module.__name__} ---\n")

    attributes = dir(module)

    main_elements = ['Fore', 'Back', 'Style', 'init', 'deinit']

    for name in main_elements:
        if hasattr(module, name):
            obj = getattr(module, name)
            print(f"Назва: {name}")
            print(f"Тип: {type(obj)}")

            doc = inspect.getdoc(obj)
            print(f"Опис: {doc if doc else 'Опис відсутній'}")

            if inspect.isclass(obj):
                print(f"Доступні атрибути класу: {', '.join([a for a in dir(obj) if not a.startswith('_')])}")

            print("-" * 30)


if __name__ == "__main__":
    inspect_library(colorama)
