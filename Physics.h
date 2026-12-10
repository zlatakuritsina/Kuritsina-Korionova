#pragma once
#include "Vec2.h" // Подключаем Vec2 и State отсюда

class System {
public:
    static constexpr double kEarthSunMu = 3.00348e-6;

    explicit System(double mu = kEarthSunMu);

    // Переводит входные полярные координаты (r, угол в градусах) в декартовы (x, y)
    static Vec2<double> polarToCartesian(double r, double angle_deg);

    // Главный физический метод: по текущим (pos, vel) считает (vel, acc)
    State computeDerivative(const State& s) const;

private:
    double mu_;
};
