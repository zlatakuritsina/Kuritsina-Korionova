cmake_minimum_required(VERSION 3.16)
project(LagrangeSim LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# 1. Сборка C++ симулятора
add_executable(lagrange_sim
    main.cpp
    Physics.cpp
    RK4Integrator.cpp
    EulerIntegrator.cpp
)

# 2. Поиск Python и создание команды для автоматического запуска обоих скриптов
find_package(Python3 COMPONENTS Interpreter REQUIRED)

add_custom_target(run_benchmarks
    COMMAND ${Python3_EXECUTABLE} benchmark.py
    COMMAND ${Python3_EXECUTABLE} benchmark_L1.py
    DEPENDS lagrange_sim
    WORKING_DIRECTORY ${CMAKE_SOURCE_DIR}
    COMMENT "Запуск расчетов и построение графиков для L4 и L1..."
)