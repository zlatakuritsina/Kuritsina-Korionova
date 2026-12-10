#pragma once
#include <cmath>

template <typename T>
struct Vec2 {
    T x{};
    T y{};

    constexpr Vec2() = default;
    constexpr Vec2(T x_val, T y_val) : x(x_val), y(y_val) {}

    // Сложение векторов
    constexpr Vec2 operator+(const Vec2& other) const {
        return {x + other.x, y + other.y};
    }

    // Вычитание векторов
    constexpr Vec2 operator-(const Vec2& other) const {
        return {x - other.x, y - other.y};
    }

    // Умножение вектора на число справа
    constexpr Vec2 operator*(T scalar) const {
        return {x * scalar, y * scalar};
    }

    // Прибавление вектора через +=
    Vec2& operator+=(const Vec2& other) {
        x += other.x;
        y += other.y;
        return *this;
    }

    // Длина (модуль) вектора
    T length() const {
        return std::hypot(x, y);
    }
};

// Умножение числа на вектор слева: scalar * v (снаружи структуры)
template <typename T>
constexpr Vec2<T> operator*(T scalar, const Vec2<T>& v) {
    return v * scalar;
}

// Фазовое состояние тела (координаты + скорость) для решателя ОДУ
struct State {
    Vec2<double> pos;
    Vec2<double> vel;

    State operator+(const State& other) const {
        return {pos + other.pos, vel + other.vel};
    }

    State operator*(double scalar) const {
        return {pos * scalar, vel * scalar};
    }
};

// Умножение числа на состояние слева: scalar * state (снаружи структуры)
inline State operator*(double scalar, const State& s) {
    return s * scalar;
}
