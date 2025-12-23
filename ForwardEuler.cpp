#include "ForwardEuler.h"

void ForwardEuler::step(System& sys, std::vector<double>& y, double t, double h)
{
    int n = sys.getNumberOfEquations();
    std::vector<double> dydt(n);
    sys.calculateRHS(y, dydt, t);
    y = y + h * dydt;
}