# Установка и сборка

Для сборки понадобятся компилятор C++ с поддержкой C++17 (GCC/MinGW, Clang или MSVC) и CMake (версии 3.16 и выше).

## Сборка проекта

Склонируйте репозиторий и перейдите в папку с проектом:

```bash
git clone <ссылка-на-репозиторий>
cd <папка-проекта>
```

Соберите исполняемый файл через CMake:

```bash
cmake -B build
cmake --build build
```

Готовый файл `lagrange_sim.exe` (или `lagrange_sim` на Linux/macOS) появится в папке `build/`.

## Графики и анализ результатов

Если нужно строить графики по выходным CSV-файлам и запускать тесты сходимости (`plot.py`, `benchmark.py`, `benchmark_L1.py`), понадобится Python 3 с установленными библиотеками `numpy`, `pandas`, `matplotlib` и `scipy`:

```bash
python -m pip install numpy pandas matplotlib scipy
```