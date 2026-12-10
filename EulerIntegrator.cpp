#include "EulerIntegrator.h"

State EulerIntegrator::step(const System& system, const State& current, double dt) const {
    const State k1 = system.computeDerivative(current);
    return current + k1 * dt;
}
