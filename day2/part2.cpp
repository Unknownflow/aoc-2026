#include <iostream>
#include <string>
#include <fstream>
#include <unordered_map>

const std::string COLORS = "roygbv";
const std::string COLORS_FURTHEST_ORDER = "rvbgyo";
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
    std::unordered_map<char, int> char_counts;

    for (char c: line) {
        char_counts[c]++;
    }

    for (char color: COLORS_FURTHEST_ORDER) {
        if (char_counts.count(color) == 0) {
            continue;
        }
        total += get_distance(start, color);
        
        int color_count = char_counts[color];
        if (color_count > 1) {
            total += get_distance(color, color) * (color_count - 1);
        }

        start = color;
    }

    std::cout << "Total: " << total;
    return 0;
}