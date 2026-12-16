// Medalló d'exemple de la SA4 (Aula Maker 1r ESO): l'abella de la Laia (Exemple_resolt.md)
// Nivell 2 «en capes»: fons de 3 mm + cos de +2 mm + ratlles de +1 mm, ales i vora de +1 mm,
// i un forat (l'ull). Fa 54 × 54 × 6 mm.
// Dors pla: s'enganxa a la rajola del rusc amb cola o cinta de doble cara.
// S'imprimeix tal com surt (fons a la placa): pla i sense suports.
//
// Tres peces (variable PECA):
//   "medallo"       → dors pla, per enganxar amb cola o cinta           → medallo_exemple_SA4.stl
//   "medallo_forat" → Nivell 3: forat de 10 mm i 2 mm de fons al dors  → medallo_exemple_SA4_forat.stl
//   "pern"          → pern de Ø9,8 × 5 mm, imprès a part (dret)         → pern_SA4.stl
// El pern entra 2 mm al medalló i 3 mm a la rajola llisa amb forat de 10 mm.
//
// Exportar (des de Recursos/Plantilles_disseny):
//   openscad -o medallo_exemple_SA4.stl medallo_exemple_SA4.scad
//   openscad -D 'PECA="medallo_forat"' -o medallo_exemple_SA4_forat.stl medallo_exemple_SA4.scad
//   openscad -D 'PECA="pern"' -o pern_SA4.stl medallo_exemple_SA4.scad
//
// Truc per a l'aula: a Bambu Studio, un canvi de color a 5 mm (pausa i canvi de filament)
// fa les ratlles i la vora d'un altre color i ensenya les capes.

D      = 54;    // diàmetre del fons (el cercle de la rajola fa 56: 1 mm de marge per banda)
FONS   = 3;     // capa 1
MOTIU  = 2;     // capa 2: cos i cap
DETALL = 1;     // capa 3: ratlles i fibló (les ales i la vora també fan 1 mm)
PECA   = "medallo";
FORAT  = 10;    // forat cec del dors (el mateix que el de la rajola)
FONS_FORAT = 2; // fondària del forat cec: deixa 1 mm de fons per sota del relleu
PERN   = 9.8;   // diàmetre del pern: el que entra just a la mostra de tetons
ALT_PERN = 5;   // 2 mm dins el medalló + 3 mm de DM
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
module medallo() difference() {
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

module pern() cylinder(d = PERN, h = ALT_PERN);

if (PECA == "pern") pern();
else if (PECA == "medallo_forat") difference() {
    medallo();
    translate([0, 0, -1]) cylinder(d = FORAT, h = FONS_FORAT + 1);
}
else medallo();
