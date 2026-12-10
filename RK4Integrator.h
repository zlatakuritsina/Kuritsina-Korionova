#pragma once
#include "Integrator.h"

class RK4Integrator: public Integrator {
public:
    State step(const System& system, const State& current, double dt) const override;
};
