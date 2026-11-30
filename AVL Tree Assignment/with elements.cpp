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
int balance(Node *n) {
    return n ? height(n->left) - height(n->right) : 0;
}
void update(Node *n) {
    n->height = 1 + max(height(n->left), height(n->right));
}

Node* rotateRight(Node *y) {
    Node* x = y->left;
    y->left = x->right;
    X->right = y;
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

Node* insert(Node *root, int key) {
    // 1. Normal BST insertion
    if (!root) return new Node(key);
    if (key < root->key) root->left = insert(root->left, key);
    else if (key > root->key) root->right = insert(root->right, key);
    else return root; // Duplicate keys not allowed

    // 2. Update height
    update(root);

    // 3. Check balance and rotate
    int b = balance(root);

    if (b > 1 && key < root->left->key)  // Left-Left Case
    return rotateRight(root);
    
    if (b < -1 && key > root->right->key)  // Right-Right Case
    return rotateLeft(root);

    if (b > 1 && key > root->left->key) {  // Left-Right Case
        root->left = rotateLeft(root->left);
        return rotateRight(root);
    }

    if (b < -1 && key < root->right->key) {  // Right-Left Case
        root->right = rotateRight(root->right);
        return rotateLeft(root);
    }

    return root; // Return the unchanged root pointer
}

void inorder(Node* n) {
    if (!n) return;
    inorder(n->left);
    cout << n->key << " ";
    inorder(n->right); 
}

void preorder(Node* n) {
    if (!n) return;
    cout << n->key << " ";
    preorder(n->left);
    preorder(n->right);
}

int main() {
    Node* root = nullptr;
    int keys[] = {40, 30, 50, 20, 60, 35, 45, 46, 41, 70};

    for (int k : keys) root = insert(root, k);

    root = insert(root, 44); // triggers the RL rotation

    cout << "Inorder: "; inorder(root); cout << endl;
    cout << "Preorder: "; preorder(root); cout << endl;

    return 0;
}

    