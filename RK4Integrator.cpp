#include "RK4Integrator.h"

State RK4Integrator::step(const System& system, const State& current, double dt) const {
    const State k1 = system.computeDerivative(current);
    const State k2 = system.computeDerivative(current + k1 * (0.5 * dt));
    const State k3 = system.computeDerivative(current + k2 * (0.5 * dt));
    const State k4 = system.computeDerivative(current + k3 * dt);

    return current + (k1 + 2.0 * k2 + 2.0 * k3 + k4) * (dt / 6.0);
}
