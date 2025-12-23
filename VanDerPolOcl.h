#pragma once
#include "System.h"

class VanDerPolOcl : public System {
    double mu; // Damping parameter

public:
    VanDerPolOcl(double mu);
    virtual unsigned int getNumberOfEquations() override;
    virtual void calculateRHS(const std::vector<double>& y, std::vector<double>& dydt, double t) override;
    virtual ~VanDerPolOcl() override = default;
};