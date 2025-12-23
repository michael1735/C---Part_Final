#include "VanDerPolOcl.h"

VanDerPolOcl::VanDerPolOcl(double mu)
{
    // Constructor implementation (if needed)
    this->mu = mu;
}

unsigned int VanDerPolOcl::getNumberOfEquations()
{
    return 2;
}

void VanDerPolOcl::calculateRHS(const std::vector<double>& y, std::vector<double>& dydt, double t)
{
    if (dydt.size() != 2) {
        dydt.resize(2);
    }

    double pos = y[0];
    double vel = y[1];

    dydt[0] = vel;
    dydt[1] = mu * (1 - pos * pos) * vel - pos;
}