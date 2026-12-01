# Пример 3: чтение через указатель, копирование и подсчёт битов.
LOAD_CONST 50, 0b101101
LOAD_CONST 51, 0b111000
LOAD_CONST 900, 50
LOAD 0, 900, 60
LOAD 1, 900, 61
POPCNT 70, 60
POPCNT 71, 61
STORE 70, 80
STORE 71, 81
