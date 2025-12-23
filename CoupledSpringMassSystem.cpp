#include "CoupledSpringMassSystem.h"

CoupledSpringMassOscillators::CoupledSpringMassOscillators(double mass1, double mass2, double spring1, double spring2, double spring3)
{
    this->m1 = mass1;
    this->m2 = mass2;
    this->k1 = spring1;
    this->k2 = spring2;
    this->k3 = spring3;
}

unsigned int CoupledSpringMassOscillators::getNumberOfEquations()
{
    return 4; // Two masses, each with position and velocity
}

void CoupledSpringMassOscillators::calculateRHS(const std::vector<double>& y, std::vector<double>& dydt, double t)
{
    if (dydt.size() != 4) {
        dydt.resize(4);
    }

    double x1 = y[0];
    double v1 = y[1];
    double x2 = y[2];
    double v2 = y[3];

    double y0_dot = 1 * v1;
    double y1_dot = -(k1 + k2) / m1 * x1 + k2 / m1 * x2;
    double y2_dot = v2;
    double y3_dot = k2 / m2 * x1 - (k2 + k3) / m2 * x2;

    dydt[0] = y0_dot;
    dydt[1] = y1_dot;
    dydt[2] = y2_dot;
    dydt[3] = y3_dot;
}