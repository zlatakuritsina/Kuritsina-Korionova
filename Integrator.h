#pragma once
#include "Physics.h"

class Integrator {
public:
    virtual ~Integrator() = default;
    virtual State step(const System& system, const State& current, double dt) const = 0;
};
