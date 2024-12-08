cmake_minimum_required(VERSION 3.29)
project(data_structures C)

set(CMAKE_C_STANDARD 90)

add_executable(data_structures main.c
        helpers.c
        myLibrary.h
        sorts/basicSorts.c
        sorts/basicSorts.h
        sorts/quickSort.c
        sorts/quickSort.h
        linkedList/linkedList.c
        linkedList/linkedList.h
        TD-01/ex-01.c
        TD-01/_TD-01.h
        TD-01/ex-02.c
        TD-01/_TD_01.c
        TD-01/ex-03.c
        TD-01/ex-04.c
        TD-01/ex-05.c
        TD-01/ex-06.c
        TD-01/ex-07.c
        TD-01/ex-08.c
        TD-01/ex-09.c
        TD-01/ex-10.c
        TD-01/ex-11.c
        TD-01/ex-12.c
        tree/binaryTree.c
        tree/binaryTree.h
)
