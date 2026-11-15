#include <stdio.h>
#define SIZE 5 //max number of elements the queue can hold

int queue[SIZE]; //array that stores the queue
int front = -1; //index of the first element; -1 indicates queue is emty
int rear = -1; //index of the last element

//Full : the slot after rear (wrapping around) is where front is
int isFull() {
    return (rear + 1) % SIZE == front;
}
//Empty : front is -1 while no element is stored
int isEmpty() {
    return front == -1;
}   

//Enqueue : add an element to the rear of the queue
void enqueue(int x) {
    if (isFull()) {
        printf("Queue Overflow\n");
        return;
    }
    if (isEmpty()) 
        front = 0;
    rear = (rear + 1) % SIZE;
    queue[rear] = x;
}

//Dequeue : remove an element from the front of the queue
void dequeue() {
    if (isEmpty()) {
        printf("Queue Underflow\n");
        return;
    }
    if (front == rear) 
        front = rear = -1;
    else 
        front = (front + 1) % SIZE;
    }

//Display : print the elements of the queue from front to rear
void display() {
    if (isEmpty()) {
        printf("Queue is empty\n");
        return;
    }   
    int i = front;
    while (1) {
        printf("%d ", queue[i]);
        if (i == rear)
            break;
        i = (i + 1) % SIZE;
    }
    printf("\n");
}

int main() {
    int choice, value;
    while (1) {
        printf("1. Enqueue\n2. Dequeue\n3. Display\n4. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &choice);
        switch (choice) {
            case 1:
                printf("Enter value to enqueue: ");
                scanf("%d", &value);
                enqueue(value);
                break;
            case 2:
                dequeue();
                break;
            case 3:
                display();
                break;
            case 4:
                return 0;
            default:
                printf("Invalid choice\n");
        }
    }
}