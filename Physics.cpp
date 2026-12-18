#include "Physics.h"
#include <algorithm>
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

// 4. Вспомогательный метод бисекции для поиска корня a_x(x) = 0 на [left, right]
double System::bisectX(double left, double right, double tol) const {
    auto f = [this](double x) {
        // Второе поле State в производной — это вектор ускорения {ax, ay}
        return computeDerivative({{x, 0.0}, {0.0, 0.0}}).vel.x;
    };

    double f_left = f(left);
    double f_right = f(right);

    if (f_left * f_right > 0.0) {
        throw std::runtime_error("На заданном интервале нет смены знака для метода бисекции");
    }

    while ((right - left) > tol) {
        const double mid = 0.5 * (left + right);
        const double f_mid = f(mid);

        if (f_mid == 0.0) {
            return mid;
        }
        if (f_left * f_mid < 0.0) {
            right = mid;
            f_right = f_mid;
        } else {
            left = mid;
            f_left = f_mid;
        }
    }

    return 0.5 * (left + right);
}

// 5. Нахождение коллинеарных точек Лагранжа L1, L2 и L3
System::CollinearPoints System::findCollinearPoints() const {
    const double sun_x = -mu_;
    const double earth_x = 1.0 - mu_;

    // Адаптивный отступ от сингулярностей (меньше радиуса сферы Хилла)
    const double hill_radius = std::cbrt(mu_ / 3.0);
    const double eps = std::min(1e-5, 0.1 * hill_radius);

    const double x_L3 = bisectX(-2.0, sun_x - eps);
    const double x_L1 = bisectX(sun_x + eps, earth_x - eps);
    const double x_L2 = bisectX(earth_x + eps, 2.0);

    return {
            {x_L1, 0.0},
            {x_L2, 0.0},
            {x_L3, 0.0}
    };
}
