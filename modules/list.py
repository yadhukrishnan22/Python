def list_len(li):
    return len(li)


def list_largest(li):
    largest = li[0]
    for i in li:
        if i > largest:
            largest = i
    return largest


def list_smallest(li):
    smallest = li[0]
    for i in li:
        if i < smallest:
            smallest = i
    return smallest


def list_rev(li):
    rev = li[::-1]
    return rev
