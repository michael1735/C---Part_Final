#include "ForcedDuffingOcl.h"

ForcedDuffingOcl::ForcedDuffingOcl(double a, double b, double d, double g, double o)
    : alpha(a)
    , beta(b)
    , delta(d)
    , gamma(g)
    , omega(o)
{
}

unsigned int ForcedDuffingOcl::getNumberOfEquations()
{
    return 2;
}

void ForcedDuffingOcl::calculateRHS(const std::vector<double>& y, std::vector<double>& dydt, double t)
{
    if (dydt.size() != 2) {
        dydt.resize(2);
    }

    double x = y[0];
    double v = y[1];

    dydt[0] = v;
    dydt[1] = -delta * v - alpha * x - beta * x * x * x + gamma * std::cos(omega * t);
}