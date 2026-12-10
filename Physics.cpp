#include "Physics.h"
#include <cmath>
#include <stdexcept>

namespace {
constexpr double kPi = 3.14159265358979323846;
}

// 1. Конструктор класса System
System::System(double mu) : mu_(mu) {
    if (mu_ <= 0.0 || mu_ >= 0.5) {
        throw std::invalid_argument("Параметр масс mu должен быть в интервале (0, 0.5)");
    }
}

// 2. Перевод из полярных координат (r, угол в градусах) в вектор декартовых координат (x, y)
Vec2<double> System::polarToCartesian(double r, double angle_deg) {
    if (r < 0.0) {
        throw std::invalid_argument("Радиус r не может быть отрицательным");
    }
    const double rad = angle_deg * kPi / 180.0;
    return {r * std::cos(rad), r * std::sin(rad)};
}

// 3. Расчет производной состояния (скорости и ускорения) в заданной точке
State System::computeDerivative(const State& s) const {
    // Солнце находится в (-mu_, 0), Земля в (1 - mu_, 0)
    const double dx1 = s.pos.x + mu_;
    const double dx2 = s.pos.x - (1.0 - mu_);
    const double y = s.pos.y;

    // Расстояния до Солнца (r1) и до Земли (r2)
    const double r1 = std::hypot(dx1, y);
    const double r2 = std::hypot(dx2, y);

    if (r1 < 1e-9 || r2 < 1e-9) {
        throw std::runtime_error("Столкновение с Солнцем или Землей!");
    }

    const double r1_cubed = r1 * r1 * r1;
    const double r2_cubed = r2 * r2 * r2;

    // Уравнения ускорений во вращающейся системе отсчета
    const double ax = 2.0 * s.vel.y + s.pos.x
                      - (1.0 - mu_) * dx1 / r1_cubed
                      - mu_ * dx2 / r2_cubed;

    const double ay = -2.0 * s.vel.x + y
                      - (1.0 - mu_) * y / r1_cubed
                      - mu_ * y / r2_cubed;

    // Возвращаем {вектор_скорости, вектор_ускорения}
    return {s.vel, {ax, ay}};
}
