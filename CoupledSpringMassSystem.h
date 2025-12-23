#pragma once
#include "System.h"

class CoupledSpringMassOscillators : public System {
    double m1; // Mass of first oscillator
    double m2; // Mass of second oscillator
    double k1; // Spring constant of first oscillator
    double k2; // Spring constant of second oscillator
    double k3; // Spring constant of coupling spring
public:
    CoupledSpringMassOscillators(double mass1, double mass2, double spring1, double spring2, double spring3);
    virtual unsigned int getNumberOfEquations() override;

    virtual void calculateRHS(const std::vector<double>& y, std::vector<double>& dydt, double t) override;

    virtual ~CoupledSpringMassOscillators() = default;
};