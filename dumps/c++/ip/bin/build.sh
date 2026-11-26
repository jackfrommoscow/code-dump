#!/bin/bash

g++ -c ../src/*.cpp

g++ -o ../final *.o

echo "The project is successfully builded. Look for 'final' execution file in the root directory"
rm *.o
