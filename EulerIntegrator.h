#pragma once
#include "Integrator.h"

class EulerIntegrator final : public Integrator {
public:
    State step(const System& system, const State& current, double dt) const override;
};
