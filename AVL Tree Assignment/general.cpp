/*Task before we meet tomorrow: Write a code to perform  insertion of new elements to balance AVL tree. Checks if it becomes imbalance and corrects the imbalance.*/

#include <iostream>
#include <algorithm>
using namespace std;

struct Node {
    int key, height;
    Node *left, *right;
    Node(int k) : key(k), height(1), left(nullptr), right(nullptr) {}
};

int height(Node *n) {
    return n ? n->height : 0;
}
int balanceFactor(Node *n) {
    return n ? height(n->left) - height(n->right) : 0;
}
void update(Node *n) {
    n->height = 1 + max(height(n->left), height(n->right));
}

Node* rotateRight(Node *y) {
    Node* x = y->left;
    y->left = x->right;
    x->right = y;
    update(y);
    update(x);
    return x;
}

Node* rotateLeft(Node *x) {
    Node* y = x->right;
    x->right = y->left;
    y->left = x;
    update(x);
    update(y);
    return y;
}

//Checks balance at this node and corrects it if necessary
Node* rebalance(Node*root, int key) {
    update(root);
    int bf = balanceFactor(root);

    if (bf <= 1 && bf >= -1) return root; // Already balanced

    cout << "Imbalance at node " <<root->key
         << " (balance factor = " << bf << ") ->" ;
}

if (bf > 1 && key < root->left->key) { // Left-Left Case
        cout << "Performing Right Rotation\n";
        return rotateRight(root);
    }
    if (bf < -1 && key > root->right->key) { // Right-Right Case
        cout << "Performing Left Rotation\n";
        return rotateLeft(root);
    }
    if (bf > 1 && key > root->left->key) { // Left-Right Case
        cout << "Left-Right case: rotate left at " << root->left->key 
             << " then rotate right\n"
        root->left = rotateLeft(root->left); 
        return rotateRight(root);
    }
    if (bf < -1 && key < root->right->key) { // Right-Left Case
        cout << "Right-Left case: rotate right at " << root->right->key 
             << " then rotate left\n"
        root->right = rotateRight(root->right);
        return rotateLeft(root);
    }

Node* insert(Node *root, int key) {
    // 1. Normal BST insertion
    if (!root) return new Node(key);
    if (key < root->key) root->left = insert(root->left, key);
    else if (key > root->key) root->right = insert(root->right, key);
    else { cout << key << "already exists, skipped\n"; return root; } // Duplicate keys not allowed

    // 2. Rebalance the tree
    return rebalance(root, key);
}

void printTree(Node* n, int space = 0) {
    if (!n) return;
    space += 6;
    printTree(n->right, space);
    cout << string(space - 6, ' ') << n->key << "\n";
    printTree(n->left, space);
}

void inorder(Node* n) {
    if (!n) return;
    inorder(n->left);
    cout << n->key << " ";
    inorder(n->right);
}

int main() {
    Node* root = nullptr;
    int keys[] = {40, 30, 50, 20, 60, 35, 45, 46, 41, 70};
    for (int k: keys) root = insert(root, k);

    cout << "Initial tree (rotated 90 degrees,root on the left):\n";
    printTree(root);

    int x;
    cout << "\nEnter new elements insert (0 to stop): ";
    while (cin >> x && x != 0) {
        cout << "\nInserting " << x << "...\n";
        root = insert(root, x);
        printTree(root);
        cout << "Inorder: "; inorder(root); cout << "\n";
        cout << "Enter new elements insert (0 to stop): ";
    }

return 0;
 
}