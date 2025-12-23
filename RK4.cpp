#include "RK4.h"

void RK4::step(System& sys, std::vector<double>& y, double t, double h)
{
    if (y.size() != sys.getNumberOfEquations()) {
        throw std::invalid_argument("State vector size does not match number of equations in the system.");
    }
    std::vector<double> k1(sys.getNumberOfEquations());
    std::vector<double> k2(sys.getNumberOfEquations());
    std::vector<double> k3(sys.getNumberOfEquations());
    std::vector<double> k4(sys.getNumberOfEquations());

    sys.calculateRHS(y, k1, t);

    sys.calculateRHS(y + 0.5 * h * k1, k2, t + 0.5 * h);

    sys.calculateRHS(y + 0.5 * h * k2, k3, t + 0.5 * h);
    sys.calculateRHS(y + h * k3, k4, t + h);

    y = y + (h / 6.0) * (k1 + 2.0 * (k2 + k3) + k4);
}