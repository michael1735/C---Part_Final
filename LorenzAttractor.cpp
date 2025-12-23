#include "LorenzAttractor.h"

LorenzAttractor::LorenzAttractor(double sigma, double rho, double beta)
    : sigma(sigma)
    , rho(rho)
    , beta(beta)
{
}

unsigned int LorenzAttractor::getNumberOfEquations()
{
    return 3;
}

void LorenzAttractor::calculateRHS(const std::vector<double>& y, std::vector<double>& dydt, double t)
{
    if (dydt.size() != 3) {
        dydt.resize(3);
    }
    dydt[0] = sigma * (y[1] - y[0]);
    dydt[1] = y[0] * (rho - y[2]) - y[1];
    dydt[2] = y[0] * y[1] - beta * y[2];
}