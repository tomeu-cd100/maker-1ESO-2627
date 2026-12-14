// Medalló d'exemple de la SA4 (Aula Maker 1r ESO): l'abella de la Laia (Exemple_resolt.md)
// Nivell 🙂 «en capes»: fons de 3 mm + cos de +2 mm + ratlles de +1 mm, ales i vora de +1 mm,
// i un forat (l'ull). Fa 54 × 54 × 6 mm.
// Dors pla: s'enganxa a la rajola del rusc amb cola o cinta de doble cara.
// S'imprimeix tal com surt (fons a la placa): pla i sense suports.
//
// Exportar (des de l'arrel del repo):
//   openscad -o Recursos/Plantilles_disseny/medallo_exemple_SA4.stl Recursos/Plantilles_disseny/medallo_exemple_SA4.scad
//
// Truc per a l'aula: a Bambu Studio, un canvi de color a 5 mm (pausa i canvi de filament)
// fa les ratlles i la vora d'un altre color i ensenya les capes.

D      = 54;    // diàmetre del fons (el cercle de la rajola fa 56: 1 mm de marge per banda)
FONS   = 3;     // capa 1
MOTIU  = 2;     // capa 2: cos i cap
DETALL = 1;     // capa 3: ratlles i fibló (les ales i la vora també fan 1 mm)
$fn = 96;

module elipse(a, b) { scale([a / 2, b / 2]) circle(d = 2); }

// --- formes en 2D (vista de dalt), centrades al disc ---
module cos()  { translate([4, -3]) elipse(30, 20); }
module cap()  { translate([-14, -3]) circle(d = 13); }
module ales() {
    translate([-1, 11]) rotate(30)  elipse(20, 12);
    translate([11, 11]) rotate(-30) elipse(20, 12);
}
module fiblo() { translate([18.5, -3]) polygon([[0, 3], [7, 0], [0, -3]]); }
module ratlles() {
    intersection() {
        cos();
        for (x = [-3, 4, 11]) translate([x, -20]) square([3, 40]);
    }
}

// --- el medalló ---
difference() {
    union() {
        color("gold") cylinder(d = D, h = FONS);                                   // capa 1: fons
        color("orange") translate([0, 0, FONS]) linear_extrude(MOTIU) {              // capa 2: motiu
            cos(); cap();
        }
        color("#333") translate([0, 0, FONS + MOTIU]) linear_extrude(DETALL) {     // capa 3: detall
            ratlles(); fiblo();
        }
        color("white") translate([0, 0, FONS]) linear_extrude(1) ales();          // ales: +1, sota el cos
        color("#333") translate([0, 0, FONS]) linear_extrude(DETALL)               // vora de 2 mm
            difference() { circle(d = D); circle(d = D - 4); }
    }
    // el forat: l'ull, un cilindre «buit» que només travessa el motiu
    translate([-17, -1, FONS]) cylinder(d = 3, h = MOTIU + 1);
}
