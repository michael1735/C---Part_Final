#pragma once
#include <vector>

/*
This file is the header file for the System class, which represents a system of linear equations.
*/

class System {
public:
    virtual unsigned int getNumberOfEquations() = 0;
    virtual void calculateRHS(const std::vector<double>& y, std::vector<double>& dydt, double t) = 0;
    virtual ~System() = default;
};