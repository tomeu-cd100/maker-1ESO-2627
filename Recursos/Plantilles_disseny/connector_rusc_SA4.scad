// Connector «corbatí» del rusc en 3D (SA4 · Pràctica 4) — Aula Maker 1r ESO
// Ajunta dues rajoles: cada meitat entra a l'osca en cua d'oronella d'una rajola
// (osca: 10 mm a la vora, 15 mm al fons, 8 mm de fondària; DM de 3 mm).
//
// Dues versions per provar la tolerància (1 punt = exacte · 2 punts = 0,2 mm més petit):
//   openscad -o connector_rusc_SA4.stl connector_rusc_SA4.scad          → les dues, una al costat de l'altra
//   openscad -D 'NOMES=1' -o connector_rusc_SA4_exacte.stl connector_rusc_SA4.scad
// S'imprimeix pla, sense suports: ~1 g i pocs minuts cadascun.

CINTURA = 10;   // amplada al mig (= vora de l'osca)
PUNTA   = 15;   // amplada als extrems (= fons de l'osca)
LLARG   = 15;   // de punta a punta (osca: 2 × 8 = 16 mm → 0,5 mm d'aire a cada fons)
GRUIX   = 3;    // = DM
NOMES   = 0;    // 0 = les dues versions · 1 = exacte · 2 = petit

module corbati(t) {
    l = LLARG / 2 - t; c = CINTURA / 2 - t; p = PUNTA / 2 - t;
    linear_extrude(GRUIX) polygon([[-l, -p], [0, -c], [l, -p], [l, p], [0, c], [-l, p]]);
}
module punts(n) for (i = [0 : n - 1]) translate([-1.6 * (n - 1) / 2 + 1.6 * i, 0, GRUIX]) cylinder(d = 1, h = 0.6, $fn = 16);

if (NOMES == 1) { corbati(0); punts(1); }
else if (NOMES == 2) { corbati(0.2); punts(2); }
else {
    translate([-10, 0, 0]) { corbati(0); punts(1); }
    translate([10, 0, 0])  { corbati(0.2); punts(2); }
}
