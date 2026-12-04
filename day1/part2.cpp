#include <iostream>
#include <string>
#include <fstream>
#include <vector>
#include <unordered_map>
#include <algorithm>

int main() {
    std::ifstream file("input.txt");
    if (!file.is_open()) {
        std::cerr << "Error: Could not open file\n";
        return 1;
    }

    std::unordered_map<std::string, int> hashmap;
    std::string line;
    int total = 1;
    
    while (std::getline(file, line)) {
        hashmap[line]++;
    }

    file.close();

    std::vector<std::pair<std::string, int>> pairs(hashmap.begin(), hashmap.end());

    std::sort(pairs.begin(), pairs.end(), [](const auto& a, const auto& b) {
        return a.second < b.second;
    });

    for (int i = 0; i < 3; i++) {
        total *= std::stoi(pairs[i].first);
    }

    std::cout << "Total: " << total;
    return 0;
}