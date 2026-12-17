// DSA Task Two: factorials of 1..n using forward and backward stacks
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

struct Entry {
    int n;
    unsigned long long value;
};

// Last In, First Out (LIFO) stack
class Stack {
    std::vector<Entry> items;

public:
    void push(Entry e) { items.push_back(e); }
    Entry pop() {
        Entry top = peek();
        items.pop_back();
        return top;
    }
    Entry peek() const {
        if (isEmpty()) throw std::underflow_error("Stack underflow");
        return items.back();
    }
    bool isEmpty() const { return items.empty(); }
    const std::vector<Entry>& bottomToTop() const { return items; }
};

const int MAX_N = 20;  // 21! is too big for unsigned long long

int readN() {
    int n;
    while (true) {
        std::cout << "Enter n (0-" << MAX_N << "): ";
        if (std::cin >> n && n >= 0 && n <= MAX_N && std::cin.peek() == '\n')
            return n;
        if (std::cin.eof()) throw std::runtime_error("No input");
        std::cin.clear();
        std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
        std::cout << "Invalid input.\n";
    }
}

Stack forwardStack(int n) {
    Stack s;
    for (int i = 1; i <= n; i++) {
        unsigned long long previous = s.isEmpty() ? 1 : s.peek().value;
        s.push({i, previous * i});
    }
    return s;
}

Stack backwardStack(int n) {
    Stack pending, results;
    for (int i = n; i >= 1; i--) pending.push({i, 0});

    unsigned long long result = 1;
    while (!pending.isEmpty()) {
        int i = pending.pop().n;
        result *= i;
        results.push({i, result});
    }
    return results;
}

void showForward(const Stack& s) {
    std::cout << "\nForward (1! to n!)\n";
    for (const Entry& e : s.bottomToTop()) {
        if (e.n == 1)
            std::cout << "1! = 1\n";
        else
            std::cout << e.n << "! = " << e.n - 1 << "! x " << e.n
                      << " = " << e.value << "\n";
    }
}

void showBackward(Stack s) {
    std::cout << "\nBackward (n! to 1!)\n";
    while (!s.isEmpty()) {
        Entry e = s.pop();
        std::cout << e.n << "! = " << e.value << "\n";
    }
}

int main() {
    int n = readN();
    if (n == 0) {
        std::cout << "0! = 1\n";
        return 0;
    }
    showForward(forwardStack(n));
    showBackward(backwardStack(n));
    return 0;
}