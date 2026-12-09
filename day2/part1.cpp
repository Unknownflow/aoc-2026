#include <iostream>
#include <string>
#include <fstream>

const std::string COLORS = "roygbv";
const int COLORS_COUNT = COLORS.length();

int get_distance(char start, char end) {
    int start_idx = COLORS.find(start);
    int end_idx = COLORS.find(end);
    
    if (start_idx < end_idx) {
        return end_idx - start_idx;
    }

    return COLORS_COUNT - start_idx + end_idx;
}

int main() {
    std::ifstream file("input.txt");
    if (!file.is_open()) {
        std::cerr << "Error: Could not open file\n";
        return 1;
    }

    std::string line;
    std::getline(file, line);
    file.close();

    int total = 0;
    char start = 'r';

    for (int i = 0; i < line.length(); i++) {
        char end = line[i];
        total += get_distance(start, end);
        start = end;
    }

    std::cout << "Total: " << total;
    return 0;
}