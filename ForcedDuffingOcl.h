#pragma once

#include "System.h"
#include <vector>
#include <cmath>

class ForcedDuffingOcl : public System {
    double alpha;
    double beta;
    double delta;
    double gamma;
    double omega;

public:
    ForcedDuffingOcl(double a, double b, double d, double g, double o);
    virtual unsigned int getNumberOfEquations() override;
    virtual void calculateRHS(const std::vector<double>& y, std::vector<double>& dydt, double t) override;
};