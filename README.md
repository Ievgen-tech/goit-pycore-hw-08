# goit-pycore-hw-08

## Швидкі команди

```powershell
# 1) Перейти в папку проєкту
cd "C:\Projects\goit\goit-pycore-hw-08"

# 2) Активувати віртуальне середовище (якщо є .venv)
& ".\.venv\Scripts\Activate.ps1"

# 3) Запустити програму
python .\main.py

# 4) (Опційно) перевірити версію Python
python --version
```

## Приклад запиту на виконання

```text
Крок 1: Запуск програми
python .\main.py

Крок 2: Додавання контактів
add
Іван
0671234567
add
Петро
0509876543

Крок 3: Перегляд і вихід
all
exit
```

## Приклад виконання

```text
Address book loaded.
Command (add, all, exit): add
Name: Іван
Phone (10 digits): 0671234567
Contact saved

Command (add, all, exit): add
Name: Петро
Phone (10 digits): 0509876543
Contact saved

Command (add, all, exit): all
Contact name: Іван, phones: 0671234567
Contact name: Петро, phones: 0509876543

Command (add, all, exit): exit
Good bye!
Address book saved
```