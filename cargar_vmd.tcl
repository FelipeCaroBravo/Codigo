# ============================================================
# CARGAR GRILLA Y CADENA EN VMD
# ============================================================

package require topotools


# ============================================================
# 0. ELIMINAR MOLECULAS CARGADAS ANTERIORMENTE
# ============================================================

foreach mol [molinfo list] {
    mol delete $mol
}

puts "Moleculas anteriores eliminadas."


# ============================================================
# DIRECTORIO DEL SCRIPT
# ============================================================

set dir [file dirname [info script]]


# ============================================================
# ARCHIVOS
# ============================================================

# Grilla
set archivoGrid "$dir/lattice.xyz"
set topoGrid "$dir/load_lattice_topo.tcl"

# Cadena
set archivoCadena "$dir/PosicionesLattice.xyz"
set topoCadena "$dir/topo.tcl"

# ============================================================
# 1. CARGAR GRILLA
# ============================================================

if {[file exists $archivoGrid]} {

    puts "Cargando grilla: $archivoGrid"

    mol new $archivoGrid type xyz autobonds off waitfor all

    set molGrid [molinfo top]

    # Asegurar que la grilla sea la molecula activa
    mol top $molGrid


    # --------------------------------------------------------
    # CARGAR TOPOLOGIA DE LA GRILLA
    # --------------------------------------------------------

    if {[file exists $topoGrid]} {

        puts "Cargando topologia de la grilla..."

        source $topoGrid

    } else {

        puts "ADVERTENCIA: no se encontro load_lattice_topo.tcl"
    }

} else {

    puts "ERROR: no se encontro lattice.xyz"
}


# ============================================================
# 2. CARGAR CADENA
# ============================================================

if {[file exists $archivoCadena]} {

    puts "Cargando cadena: $archivoCadena"

    mol new $archivoCadena type xyz autobonds off waitfor all

    set molCadena [molinfo top]

    # Asegurar que la cadena sea la molecula activa
    mol top $molCadena


    # ========================================================
    # 3. TOPOLOGIA DE LA CADENA
    # ========================================================

    if {[file exists $topoCadena]} {

        puts "Se encontro topo.tcl"
        puts "Usando topologia definida para la cadena"

        source $topoCadena

    } else {

        puts "No se encontro topo.tcl"
        puts "Creando cadena lineal automaticamente"

        set numAtoms [molinfo $molCadena get numatoms]

        for {set i 0} {$i < ($numAtoms - 1)} {incr i} {

            set j [expr {$i + 1}]

            topo addbond $i $j
        }
    }


    # ========================================================
    # 4. REPRESENTACION VISUAL DE POSICIONESLATTICE
    # ========================================================

    # Seleccion: all
    mol modselect 0 $molCadena all

    # Drawing Method: CPK
    # Sphere Scale: 8.0
    # Bond Radius: 7.0
    # Sphere Resolution: 12
    # Bond Resolution: 12
    mol modstyle 0 $molCadena CPK 8.0 7.0 12 12

    # Coloring Method: Index
    mol modcolor 0 $molCadena Index

    # Material: Opaque
    mol modmaterial 0 $molCadena Opaque
} else {
    puts "ERROR: no se encontro PosicionesLattice.xyz"
}
# ============================================================
# 5. AJUSTAR VISTA
# ============================================================
display resetview
puts "=========================================="
puts "Carga terminada"
puts "=========================================="