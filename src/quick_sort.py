from src.my_array import MyArray


def quick_sort(array: MyArray) -> MyArray:
    quick_sort_recursive(array, 0, len(array) - 1)

    return array


def quick_sort_recursive(array, inicio, fim):

    if inicio < fim:

        pivot_index = partition(array, inicio, fim)

        quick_sort_recursive(array, inicio, pivot_index - 1)
        quick_sort_recursive(array, pivot_index + 1, fim)


def partition(array, inicio, fim):

    pivot = array[fim]

    i = inicio - 1

    for j in range(inicio, fim):

        if array[j] <= pivot:

            i += 1

            # troca os elementos
            temp = array[i]
            array[i] = array[j]
            array[j] = temp

    # coloca o pivô na posição correta
    temp = array[i + 1]
    array[i + 1] = array[fim]
    array[fim] = temp

    return i + 1
