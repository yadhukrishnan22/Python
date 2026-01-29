
# program to sort elements in array using bubblesort

def bubblesort(Arr):

    n = len(Arr)

    for i in range(n):

        for j in range(0, n - i - 1):

            if Arr[j] > Arr[j + 1]:

                Arr[j], Arr[j+1] = Arr[j + 1], Arr[j]



Arr = [40, 10, 50, 12]

bubblesort(Arr)

for i in range(len(Arr)):
    print(Arr[i], end=" ")



