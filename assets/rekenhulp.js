/* Rekenhulp van het Groen Liberaal Platform, voor in de browser.
   Dezelfde rekenregels als rekenhulp/rekenhulp.py. De getallen komen uit _data/rekenmodel.json
   (python3 rekenhulp/site_model.py). Of beide hetzelfde uitrekenen, controleert
   python3 rekenhulp/tests/site_model.py. Wijzig je een regel hier, wijzig hem dan ook in rekenhulp.py. */
(function (root) {
  'use strict';

  function maak(model) {
    var P = model.nu, H = model.hypotheek, AK = model.arbeidskorting;
    var max = Math.max, min = Math.min;

    function som(p) { return p.loon + p.winst + p.aow + p.pensioen; }

    function eerste(lijst, beter) {           // index van het eerste hoogste of laagste, zoals max() en min() in Python
      var i, beste = 0;
      for (i = 1; i < lijst.length; i++) if (beter(lijst[i], lijst[beste])) beste = i;
      return beste;
    }
    function hoogste(lijst) { return eerste(lijst, function (a, b) { return a > b; }); }
    function laagste(lijst) { return eerste(lijst, function (a, b) { return a < b; }); }

    function box1(inkomen, aow) {
      var t1 = aow ? P.tarief1_aow : P.tarief1;
      return min(inkomen, P.schijf1_grens) * t1
        + max(0, min(inkomen, P.schijf2_grens) - P.schijf1_grens) * P.tarief2
        + max(0, inkomen - P.schijf2_grens) * P.tarief3;
    }

    function arbeidskorting(a, aow) {
      if (a <= 0) return 0;
      var k = 0, onder = 0, i;
      for (i = 0; i < AK.length; i++) {
        if (a <= AK[i][0]) { k = AK[i][1] + AK[i][2] * (a - onder); break; }
        onder = AK[i][0];
      }
      return aow ? k / 2 : k;
    }

    function kinderbijslag(kinderen) {
      var t = 0;
      kinderen.forEach(function (k) {
        if (k < 6) t += P.kinderbijslag_0_5;
        else if (k < 12) t += P.kinderbijslag_6_11;
        else if (k < 18) t += P.kinderbijslag_12_17;
      });
      return t;
    }

    /* Aftrekbare rente min het eigenwoningforfait. Positief is aftrek, negatief een bijtelling. */
    function eigenwoningpost(h) {
      var saldo = h.hypotheekrente - P.eigenwoningforfait * h.woz;
      return saldo >= 0 ? saldo : saldo * (1 - h.hillen);
    }

    function restschuld(jaren, rente, looptijd) {
      jaren = min(max(jaren, 0), looptijd);
      return (1 - Math.pow(1 + rente, -(looptijd - jaren))) / (1 - Math.pow(1 + rente, -looptijd));
    }

    /* Hetzelfde huishouden in een later jaar, in prijzen van 2026. */
    function inJaar(h, jaar) {
      var t = jaar - H.basisjaar;
      if (t <= 0 || !(h.hypotheekrente || h.woz)) return h;
      var start = h.hypotheek_start, deel = 1, i;
      if (h.hypotheek_vorm !== 'aflossingsvrij') {
        i = start >= 2022 ? H.rente_nieuw : H.rente_bestaand;
        deel = restschuld(jaar - start, i, H.looptijd) / restschuld(H.basisjaar - start, i, H.looptijd);
      }
      if (jaar >= max(start, 2001) + H.aftrek_jaren) deel = 0;
      var kopie = {}, k;
      for (k in h) kopie[k] = h[k];
      kopie.hypotheekrente = h.hypotheekrente * deel / Math.pow(1 + H.inflatie, t);
      kopie.woz = h.woz * Math.pow((1 + H.woz_groei) / (1 + H.inflatie), t);
      kopie.hillen = max(0, H.hillen_2026 - H.hillen_stap * t);
      return kopie;
    }

    function nuPersoon(p, jongste, alleen, hra, iackRecht) {
      var arbeid = p.loon + p.winst, winst = p.winst, beperkt = 0, mkb;
      if (p.winst > 0) {
        if (p.urencriterium) winst -= P.zelfstandigenaftrek;
        mkb = P.mkb_vrijstelling * max(0, winst);
        winst -= mkb;
        beperkt += mkb;
      }
      beperkt += max(0, hra);
      var inkomen = p.loon + winst + p.aow + p.pensioen - hra;
      var bruto = box1(max(0, inkomen), p.aow_leeftijd);
      var inSchijf3 = min(beperkt, max(0, inkomen + beperkt - P.schijf2_grens));
      bruto += inSchijf3 * (P.tarief3 - P.aftrek_max_tarief);
      var ahk, extra = 0;
      if (p.aow_leeftijd) {
        ahk = max(0, P.ahk_max_aow - P.ahk_afbouw_aow * max(0, inkomen - P.ahk_afbouw_vanaf));
        extra = max(0, P.ouderenkorting - P.ouderenkorting_afbouw * max(0, inkomen - P.ouderenkorting_grens))
          + (alleen ? P.alleenstaande_ouderenkorting : 0);
      } else {
        ahk = max(0, P.ahk_max - P.ahk_afbouw * max(0, inkomen - P.ahk_afbouw_vanaf));
      }
      var iack = 0;
      if (iackRecht && jongste !== null && jongste < 12 && arbeid > P.iack_vanaf) {
        iack = min(P.iack_max, P.iack_pct * (arbeid - P.iack_vanaf));
      }
      var belasting = max(0, bruto - (ahk + arbeidskorting(arbeid, p.aow_leeftijd) + extra + iack));
      return { bruto: som(p), belasting: belasting, inkomen: inkomen };
    }

    function nu(h) {
      var alleen = h.personen.length === 1;
      var jongste = h.kinderen.length ? Math.min.apply(null, h.kinderen) : null;
      var hra = eigenwoningpost(h);
      var idx = hoogste(h.personen.map(function (p) { return p.loon + p.winst + p.pensioen; }));
      var iackIdx = laagste(h.personen.map(function (p) { return p.loon + p.winst; }));
      var bruto = 0, belasting = 0, toets = 0;
      h.personen.forEach(function (p, i) {
        var r = nuPersoon(p, jongste, alleen, i === idx ? hra : 0, i === iackIdx);
        bruto += r.bruto; belasting += r.belasting; toets += r.inkomen;
      });
      var ztMax = alleen ? P.zorgtoeslag_max_alleen : P.zorgtoeslag_max_partners;
      var zt = max(0, ztMax - P.zorgtoeslag_afbouw * max(0, toets - P.zorgtoeslag_drempel));
      var kgb = 0;
      if (h.kinderen.length) {
        var kids = h.kinderen.filter(function (k) { return k < 18; });
        var m = P.kgb_per_kind * kids.length;
        kids.forEach(function (k) { if (k >= 12 && k <= 15) m += P.kgb_12_15; if (k >= 16) m += P.kgb_16_17; });
        if (alleen) m += P.kgb_alo_kop;
        kgb = max(0, m - P.kgb_afbouw * max(0, toets - (alleen ? P.kgb_grens_alleen : P.kgb_grens_partners)));
      }
      return { netto: bruto - belasting + zt + kgb + kinderbijslag(h.kinderen) + h.huurtoeslag, kindtegoed: 0 };
    }

    function glp(h, G) {
      var hra = eigenwoningpost(h) * G.hra_rest;
      var idx = hoogste(h.personen.map(function (p) { return p.loon + p.winst + p.pensioen; }));
      var ouderIdx = laagste(h.personen.map(function (p) { return p.loon + p.winst; }));
      var jongste = h.kinderen.length ? Math.min.apply(null, h.kinderen) : null;
      var bruto = 0, belasting = 0;
      h.personen.forEach(function (p, i) {
        var winst = p.winst;
        if (winst > 0) {
          winst -= P.mkb_vrijstelling * (min(winst, G.mkb_klein_grens) + G.mkb_rest * max(0, winst - G.mkb_klein_grens));
        }
        var inkomen = p.loon + winst + p.aow + p.pensioen - (i === idx ? hra : 0);
        var ink = max(0, inkomen), b;
        if (G.tarief_laag !== undefined && G.tarief_laag !== null) {
          b = min(ink, G.grens_laag) * G.tarief_laag
            + max(0, min(ink, G.toptarief_grens) - G.grens_laag) * G.tarief
            + max(0, ink - G.toptarief_grens) * G.toptarief;
        } else {
          b = ink * G.tarief + max(0, ink - G.toptarief_grens) * (G.toptarief - G.tarief);
        }
        if (i === idx && hra > 0) {
          b += min(hra, max(0, ink + hra - G.toptarief_grens)) * (G.toptarief - P.aftrek_max_tarief);
        }
        if (p.aow_leeftijd) {
          b -= min(ink, G.premiegrens) * G.aow_premie_gat;
          b += G.aow_bijdrage * max(0, min(ink, G.premiegrens) - G.aow_bijdrage_vrij);
        }
        var zb = max(0, som(p) - G.zorgbijdrage_grens) * G.zorgbijdrage_pct;
        if (G.zorgbijdrage_max !== undefined && G.zorgbijdrage_max !== null) zb = min(zb, G.zorgbijdrage_max);  // maximum per persoon
        b += zb;
        var recht = (p.loon + p.winst + p.aow) > 0 || p.pensioen > 0;
        var arbeid = p.loon + p.winst;
        var werk = min(G.werkkorting_max, G.werkkorting_pct * arbeid);
        if (G.werkkorting_afbouw) werk = max(0, werk - G.werkkorting_afbouw * max(0, arbeid - G.werkkorting_afbouw_vanaf));
        if (jongste !== null && jongste < 12 && arbeid > 0 && i === ouderIdx) {
          werk += G.ouderkorting_pct
            ? min(G.ouderkorting, G.ouderkorting_pct * max(0, arbeid - (G.ouderkorting_vanaf || 0)))
            : G.ouderkorting;
        }
        if (p.winst > 0 && p.urencriterium) werk += G.ondernemerskorting || 0;
        var ouder = p.aow_leeftijd ? G.ouderenkorting : 0;
        var alg = G.korting;
        if (G.korting_afbouw) {
          var vloer = G.korting_afbouw_vloer !== undefined ? G.korting_afbouw_vloer : (G.zorgdeel || 0);
          alg = max(vloer, G.korting - G.korting_afbouw * max(0, ink - (G.korting_afbouw_vanaf || 0)));
        }
        if (h.personen.length === 1) alg += G.alleen_extra || 0;
        var t = b - alg - werk - ouder;
        if (t < 0 && !recht) {
          var jong = h.kinderen.some(function (k) { return k < 18; });
          t = max(t, -(jong ? (G.korting_partner_kind !== undefined ? G.korting_partner_kind : G.korting) : G.zorgdeel));
        }
        bruto += som(p);
        belasting += t;
      });
      var kids = h.kinderen.filter(function (k) { return k < 18; });
      var kind = G.kindbedrag * kids.length + G.kindbedrag_12plus * kids.filter(function (k) { return k >= 12; }).length;
      if (kids.length && h.personen.length === 1) kind += G.alo_bedrag;
      var top = Math.max.apply(null, h.personen.map(som));
      kind = max(G.kind_vloer * kids.length, kind - G.kind_afbouw * max(0, top - G.kind_afbouw_grens));
      var kindtegoed = 150 * kids.filter(function (k) { return k >= 4; }).length;
      return { netto: bruto - belasting + kind + kinderbijslag(h.kinderen) + h.huurtoeslag + kindtegoed, kindtegoed: kindtegoed };
    }

    /* Verschil met het oude stelsel in het jaar zelf, zonder kindtegoed en zonder btw op horeca. */
    function verschil(h, jaar, G) {
      var hj = inJaar(h, jaar), g = glp(hj, G);
      return g.netto - g.kindtegoed - nu(hj).netto;
    }

    function bereken(h) {
      var S = model.stadia, zonder = {}, k;
      for (k in S.acht) zonder[k] = S.acht[k];
      zonder.hra_rest = 1;
      var acht = verschil(h, H.jaar_acht, S.acht), stelsel = verschil(h, H.jaar_acht, zonder);
      return {
        nu: nu(h).netto,
        acht: acht,
        acht_stelsel: stelsel,
        acht_woning: acht - stelsel,
        later: verschil(h, H.jaar_eind, S.later),
        twee: verschil(h, H.jaar_eind, S.twee)
      };
    }

    return { nu: nu, glp: glp, inJaar: inJaar, bereken: bereken };
  }

  function persoon(p) {
    p = p || {};
    return { loon: p.loon || 0, winst: p.winst || 0, urencriterium: !!p.urencriterium, aow: p.aow || 0,
      pensioen: p.pensioen || 0, aow_leeftijd: !!p.aow_leeftijd };
  }

  function huishouden(h) {
    return { personen: h.personen.map(persoon), kinderen: h.kinderen || [], hypotheekrente: h.hypotheekrente || 0,
      woz: h.woz || 0, huurtoeslag: h.huurtoeslag || 0, hypotheek_start: h.hypotheek_start || 2026,
      hypotheek_vorm: h.hypotheek_vorm || 'annuiteit', hillen: h.hillen === undefined ? 1 : h.hillen };
  }

  var api = { maak: maak, huishouden: huishouden };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.GLPRekenhulp = api;
})(typeof window !== 'undefined' ? window : this);
