#pragma once

#include "Integrator.h"
#include <vector>
#include "System.h"
#include "VectorTools.h"
#include <stdexcept>

class RK4 : public Integrator {
public:
    virtual void step(System& system, std::vector<double>& y, double t, double h) override;
};