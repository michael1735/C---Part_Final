#include "Solver.h"
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>

// Include the specific systems implementations
#include "CoupledSpringMassSystem.h"
#include "ForcedDuffingOcl.h"
#include "LorenzAttractor.h"
#include "VanDerPolOcl.h"

// include the specific integrators implementations
#include "ForwardEuler.h"
#include "RK4.h"

Solver::Solver(const std::string& filepath)
{
    std::ifstream file(filepath);
    if (!file.is_open()) {
        throw std::runtime_error("Could not open configuration file: " + filepath);
    }

    // Get the first line of cofiguration
    int ODE_id, Scheme_id;
    file >> ODE_id >> Scheme_id >> t_end >> h;

    t = 0.0; // initialize current time
    // Get the system parameters
    if (ODE_id == 0) { // Coupled Spring-Mass System
        double m1, m2, k1, k2, k3;
        file >> m1 >> m2 >> k1 >> k2 >> k3;
        system = new CoupledSpringMassOscillators(m1, m2, k1, k2, k3);
    } else if (ODE_id == 1) { // Forced Duffing Oscillator
        double a, b, d, g, o;
        file >> a >> b >> d >> g >> o;
        system = new ForcedDuffingOcl(a, b, d, g, o);
    } else if (ODE_id == 2) { // Lorenz Attractor
        double sigma, rho, beta;
        file >> sigma >> rho >> beta;
        system = new LorenzAttractor(sigma, rho, beta);
    } else if (ODE_id == 3) { // Van der Pol Oscillator
        double mu;
        file >> mu;
        system = new VanDerPolOcl(mu);
    } else {
        throw std::runtime_error("Unknown ODE system ID: " + std::to_string(ODE_id));
    }
    // Initialize the state vector
    y.resize(system->getNumberOfEquations());
    for (double& yi : y) {
        file >> yi;
        // std::cout << "Initial y: " << yi << std::endl; output to ensure the initial conditions are read correctly
    }

    // Set up the integrator
    if (Scheme_id == 0) { // Forward Euler
        integrator = new ForwardEuler();
    } else if (Scheme_id == 1) { // RK4
        integrator = new RK4();
    } else {
        delete system; // delete created system to avoid memory leak
        throw std::runtime_error("Unknown integration scheme ID: " + std::to_string(Scheme_id));
    }

    // after reading, close the file
    file.close();
}

Solver::~Solver()
{
    delete system;
    delete integrator;
}

void Solver::solve()
{
    std::ofstream outfile("output.txt", std::ios::out | std::ios::trunc);
    if (!outfile.is_open()) {
        throw std::runtime_error("Could not open output file: output.txt");
    }

    outfile << std::fixed << std::setprecision(6);

    while (t <= t_end + 1e-9) { // small tolerance to include t_end
        outfile << t << " ";
        for (const double& yi : y) {
            outfile << " " << yi;
        }
        integrator->step(*system, y, t, h);
        outfile << "\n";
        t += h;
    }
    outfile.close();
}