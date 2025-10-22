void BubbleSprting(int *value, int size) {
    int x,y,temp;
    for (x=0;x<size;x++) {
        for (y=0;y<size-x;y++) {
            if (value[y]<value[y+1]) {
                temp=value[y];
                value[y]=value[y+1];
                value[y+1]=temp;
            }
        }
    }
}
