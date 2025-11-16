#!/bin/bash

sed -n '/\.hdf5/{n;p;}' $1
