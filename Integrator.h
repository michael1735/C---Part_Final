#pragma once
#include "System.h"
#include <vector>

/*
This file is the header file for the Integrator class, which provides an interface for numerical integration methods.
*/
class Integrator {
public:
    virtual ~Integrator() = default;
    /*
    step: Performs a single integrations step.
    @param system: The system of equations to integrate.
    @param y: The current state vector, which will be updated in place.
    @param theta: The current parameter vector, which will be updated in place.
    @param h: The time step size.
    */
    virtual void step(System& system, std::vector<double>& y, double t, double h) = 0;
};