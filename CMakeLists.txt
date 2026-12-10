cmake_minimum_required(VERSION 3.16)
project(LagrangeSim LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_executable(lagrange_sim
    main.cpp
    Physics.cpp
    RK4Integrator.cpp
    EulerIntegrator.cpp
)