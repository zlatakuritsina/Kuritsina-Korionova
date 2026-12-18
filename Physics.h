#pragma once
#include "Vec2.h" // Подключаем Vec2 и State отсюда

class System {
public:
    static constexpr double kEarthSunMu = 3.00348e-6;

    // Структура для хранения координат трех коллинеарных точек Лагранжа
    struct CollinearPoints {
        Vec2<double> L1;
        Vec2<double> L2;
        Vec2<double> L3;
    };

    explicit System(double mu = kEarthSunMu);

    // Переводит входные полярные координаты (r, угол в градусах) в декартовы (x, y)
    static Vec2<double> polarToCartesian(double r, double angle_deg);

    // Главный физический метод: по текущим (pos, vel) считает (vel, acc)
    State computeDerivative(const State& s) const;

    // Находит координаты точек L1, L2 и L3 методом бисекции
    CollinearPoints findCollinearPoints() const;

private:
    double mu_;

    // Вспомогательный метод бисекции для поиска корня ускорения a_x(x) = 0 на отрезке [left, right]
    double bisectX(double left, double right, double tol = 1e-13) const;
};
