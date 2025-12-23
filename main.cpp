#include "Solver.h"
#include <iostream>

int main() {
    std::string filepath = "parameters.txt";
    try {
        Solver solver(filepath);
        solver.solve();
    } catch (const std::exception& e) {
        std::cerr << "Error: " << e.what() << std::endl;
        return 1;
    }
    return 0;
}