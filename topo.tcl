package require topotools

# Cadena principal
topo addbond 0 1
topo addbond 1 2
topo addbond 2 3
topo addbond 3 4
topo addbond 4 5
topo addbond 5 6
topo addbond 6 7
topo addbond 7 8
topo addbond 8 9

# Ramificacion desde 3
topo addbond 3 10
topo addbond 10 11
topo addbond 11 12

# Ramificacion desde 5
topo addbond 5 13
topo addbond 13 14

# Ramificacion desde 6
topo addbond 6 15

# Ramificacion desde 8
topo addbond 8 16
topo addbond 16 17

# Ramificacion secundaria desde 10
topo addbond 10 18
topo addbond 18 19