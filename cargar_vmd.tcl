# ============================================
# Script VMD: cargar grilla y cadena con topologia
# ============================================

# Carpeta donde estan los archivos
set dir "D:/u/ProgramaDeHonor/Codigo"

# Archivos de entrada
set archivoGrilla "$dir/icosidodecaedro_truncado.xyz"
set topoGrilla "$dir/icosidodecaedro_truncado_topo.tcl"

set archivoCadena "$dir/PosicionesLattice.xyz"
set topoCadena "$dir/topo.tcl"

# Borrar moleculas cargadas anteriormente
mol delete all

# Cargar paquete TopoTools
package require topotools

# ============================================
# 1. Cargar grilla
# ============================================

mol new $archivoGrilla type xyz waitfor all autobonds off
set molGrilla [molinfo top]

# Si existe archivo de topologia para la grilla, cargarlo
if {[file exists $topoGrilla]} {
    mol top $molGrilla
    source $topoGrilla
    puts "Topologia de la grilla cargada"
} else {
    puts "No se encontro topologia para la grilla"
}

# Estilo visual de la grilla
mol modstyle 0 $molGrilla Lines
mol modcolor 0 $molGrilla ColorID 10
mol modmaterial 0 $molGrilla Transparent

# ============================================
# 2. Cargar cadena
# ============================================

mol new $archivoCadena type xyz waitfor all autobonds off
set molCadena [molinfo top]

# Cargar topologia de la cadena
if {[file exists $topoCadena]} {
    mol top $molCadena
    source $topoCadena
    puts "Topologia de la cadena cargada"
} else {
    puts "No se encontro topologia de cadena"
}

# Estilo visual de la cadena
mol modstyle 0 $molCadena CPK 5.0 5.0 12.0 12.0
mol modcolor 0 $molCadena Index
mol modmaterial 0 $molCadena Opaque
mol modselect 0 $molCadena all

# Ir al primer frame
animate goto 0

# Centrar vista
display resetview