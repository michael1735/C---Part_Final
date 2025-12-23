#pragma once
#include "System.h"

class LorenzAttractor : public System {
    double sigma;
    double rho;
    double beta;

public:
    LorenzAttractor(double sigma = 10.0, double rho = 28.0, double beta = 8.0 / 3.0);
    virtual unsigned int getNumberOfEquations() override;
    virtual void calculateRHS(const std::vector<double>& y, std::vector<double>& dydt, double t) override;
};