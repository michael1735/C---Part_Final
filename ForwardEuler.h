#pragma once

#include "Integrator.h"
#include "System.h"
#include "VectorTools.h"
#include <vector>

class ForwardEuler : public Integrator {
public:
    virtual void step(System& system, std::vector<double>& y, double t, double h) override;
};