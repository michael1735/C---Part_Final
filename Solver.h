#pragma once

#include "Integrator.h"
#include "System.h"
#include <string>
#include <vector>

class Solver {

    // State of the solutions
    std::vector<double> y;

    // Pointers to the system and integrator
    System* system;
    Integrator* integrator;

    // parameters for the simulation
    double h; // time step size
    double t; // current time
    double t_end; // end time
public:
    Solver(const std::string& filepath);
    ~Solver();
    void solve();
};