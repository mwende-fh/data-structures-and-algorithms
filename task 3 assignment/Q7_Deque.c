#include <stdio.h>
#define MAX 5

int deque[MAX];
int front = -1, rear = -1;
int isFull() {
    return (rear + 1) % MAX == front;
}
int isEmpty() {
    return front == -1;
}

void insertFront(int x) {
    if (isFull()) {
        printf("Deque Overflow\n");
        return;
    }
    if (isEmpty()) 
        front = rear = 0;
    else 
        front = (front - 1 + MAX) % MAX;
    deque[front] = x;
}

void insertRear(int x) {
    if (isFull()) {
        printf("Deque Overflow\n");
        return;
    }
    if (isEmpty()) 
        front = rear = 0;
    else 
        rear = (rear + 1) % MAX;
    deque[rear] = x;
}

void deleteFront() {
    if (isEmpty()) {
        printf("Deque Underflow\n");
        return;
    }
    printf("Deleted from front: %d\n", deque[front]);
    if (front == rear) 
        front = rear = -1;
    else 
        front = (front + 1) % MAX;
}

void deleteRear() {
    if (isEmpty()) {
        printf("Deque Underflow\n");
        return;
    }
    printf("Deleted from rear: %d\n", deque[rear]);
    if (front == rear) 
        front = rear = -1;
    else 
        rear = (rear - 1 + MAX) % MAX;
}