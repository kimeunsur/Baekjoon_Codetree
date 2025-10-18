struct semaphore {
    int value;
    Queue<process> q;
}

P(semaphore s) {
    s.value=s.value-1;
    if (s.value<0) {
        q.push(p);
        block();
    }
}

V(semaphore s) {
    s.value=s.value+1;
    if (s.value<=0) {
        Process p=q.pop();
        wakeup(p);
    }
}

#include <semaphore.h>
#include <pthread.h>

sem_t sem;

int main(void) {
    sem_init(&sem,0,1); // 초기값 1
    sem_wait(&sem); // P 연산
    sem_post(&sem); // V 연산
    sem_destroy(&sem);
}
