/* Simple Owner Tools - calculator math. Pure functions, no tracking. */
(function (root) {
  function num(v) { var n = parseFloat(v); return isFinite(n) ? n : 0; }
  function round2(n) { return Math.round((n + Number.EPSILON) * 100) / 100; }

  // Job price from costs and a target margin.
  function jobPrice(o) {
    var materials = num(o.materials), hours = num(o.hours), rate = num(o.rate);
    var other = num(o.other), overheadPct = num(o.overheadPct), marginPct = num(o.marginPct);
    var labor = hours * rate;
    var direct = materials + labor + other;
    var overhead = direct * overheadPct / 100;
    var cost = direct + overhead;
    if (marginPct >= 100) return { error: 'Margin must be under 100%.' };
    var price = cost / (1 - marginPct / 100);
    var profit = price - cost;
    return {
      labor: labor, direct: direct, overhead: overhead, cost: cost,
      price: price, profit: profit,
      marginPct: price > 0 ? profit / price * 100 : 0,
      markupPct: cost > 0 ? profit / cost * 100 : 0
    };
  }
  function marginFromMarkup(markupPct) { var m = num(markupPct) / 100; return m <= -1 ? NaN : m / (1 + m) * 100; }
  function markupFromMargin(marginPct) { var m = num(marginPct) / 100; return m >= 1 ? NaN : m / (1 - m) * 100; }

  // Standard fixed-rate loan payment.
  function mortgagePayment(loan, ratePct, years) {
    loan = num(loan); var r = num(ratePct) / 100 / 12; var n = num(years) * 12;
    if (loan <= 0 || n <= 0) return 0;
    if (r === 0) return loan / n;
    return loan * r / (1 - Math.pow(1 + r, -n));
  }

  function rentalCashFlow(o) {
    var rent = num(o.rent) + num(o.otherIncome);
    var vacancy = rent * num(o.vacancyPct) / 100;
    var collected = rent - vacancy;
    var mgmt = collected * num(o.mgmtPct) / 100;
    var expenses = num(o.tax) + num(o.insurance) + num(o.repairs) + num(o.utilities) + num(o.hoa) + num(o.otherExp) + mgmt;
    var noi = collected - expenses;
    var payment = (o.payment !== undefined && o.payment !== '' && num(o.payment) > 0)
      ? num(o.payment) : mortgagePayment(o.loan, o.ratePct, o.years);
    var cash = noi - payment;
    var price = num(o.price), invested = num(o.cashInvested);
    return {
      gross: rent, vacancy: vacancy, collected: collected, mgmt: mgmt, expenses: expenses,
      noi: noi, noiYear: noi * 12, payment: payment,
      cashFlow: cash, cashFlowYear: cash * 12,
      capRatePct: price > 0 ? noi * 12 / price * 100 : null,
      cashOnCashPct: invested > 0 ? cash * 12 / invested * 100 : null
    };
  }

  function daysInMonth(y, m) { return new Date(Date.UTC(y, m, 0)).getUTCDate(); } // m = 1..12
  // dateStr: YYYY-MM-DD. mode: 'in' (move-in day through month end) or 'out' (1st through move-out day).
  function proratedRent(rent, dateStr, mode) {
    rent = num(rent);
    var p = String(dateStr).split('-');
    var y = parseInt(p[0], 10), m = parseInt(p[1], 10), d = parseInt(p[2], 10);
    if (!y || !m || !d) return { error: 'Pick a date.' };
    var dim = daysInMonth(y, m);
    if (d > dim) return { error: 'That date is not in this month.' };
    var days = mode === 'out' ? d : dim - d + 1;
    var dailyActual = rent / dim, daily365 = rent * 12 / 365, daily360 = rent / 30;
    return {
      daysInMonth: dim, days: days,
      dailyActual: dailyActual, daily365: daily365, daily360: daily360,
      actual: round2(dailyActual * days), y365: round2(daily365 * days), y360: round2(daily360 * days)
    };
  }


  // Rent late fee. Fee applies only when daysLate > graceDays.
  function lateFee(o) {
    var rent = num(o.rent), grace = num(o.graceDays), late = num(o.daysLate);
    if (late <= grace) return { fee: 0, total: rent, capped: false, inGrace: true };
    var fee = num(o.flat) + rent * num(o.pct) / 100 + num(o.daily) * (late - grace);
    var caps = [];
    if (num(o.capFlat) > 0) caps.push(num(o.capFlat));
    if (num(o.capPct) > 0) caps.push(rent * num(o.capPct) / 100);
    var cap = caps.length ? Math.min.apply(null, caps) : Infinity;
    var capped = fee > cap; if (capped) fee = cap;
    return { fee: fee, total: rent + fee, capped: capped, inGrace: false };
  }
  // Lawn mowing price per visit from time on site.
  function mowingPrice(o) {
    var acres = num(o.acres), aph = num(o.acresPerHour);
    var mowHours = aph > 0 ? acres / aph : 0;
    var hours = mowHours + num(o.trimHours) + num(o.travelHours);
    var raw = hours * num(o.rate) * (1 + num(o.surchargePct) / 100);
    var price = Math.max(raw, num(o.minimum));
    return { mowHours: mowHours, hours: hours, raw: raw, price: price, minApplied: price > raw,
      perAcre: acres > 0 ? price / acres : 0 };
  }
  // Security deposit: deposit minus unpaid rent and itemized deductions.
  function depositReturn(deposit, items) {
    var total = 0; (items || []).forEach(function (v) { total += num(v); });
    var refund = num(deposit) - total;
    return { deductions: total, refund: refund > 0 ? refund : 0, tenantOwes: refund < 0 ? -refund : 0 };
  }


  // Lawn mowing price per visit from lawn size (sq ft) and time on site.
  function lawnPrice(o) {
    var sqft = num(o.sqft), sph = num(o.sqftPerHour);
    var mowHours = sph > 0 ? sqft / sph : 0;
    var otherHours = (num(o.trimMin) + num(o.cleanupMin) + num(o.travelMin)) / 60;
    var hours = mowHours + otherHours;
    var raw = hours * num(o.rate) * (1 + num(o.surchargePct) / 100) + num(o.fuel);
    var price = Math.max(raw, num(o.minimum));
    var recurring = price * (1 - num(o.discountPct) / 100);
    return { mowHours: mowHours, hours: hours, raw: raw, price: price, minApplied: price > raw,
      recurring: recurring, season: recurring * num(o.visits),
      per1000: sqft > 0 ? price / (sqft / 1000) : 0 };
  }
  // Snow removal price per visit, plus a seasonal contract.
  function snowPrice(o) {
    var area = num(o.sqft), sph = num(o.sqftPerHour);
    var clearHours = sph > 0 ? area / sph : 0;
    var hours = clearHours + (num(o.setupMin) + num(o.travelMin)) / 60;
    var labor = hours * num(o.rate) * (1 + num(o.deepPct) / 100);
    var material = num(o.material) * (1 + num(o.materialMarkupPct) / 100);
    var raw = labor + num(o.equipment) + material;
    var price = Math.max(raw, num(o.minimum));
    var contractVisit = price * (1 - num(o.contractDiscountPct) / 100);
    var season = contractVisit * num(o.pushes);
    var months = num(o.months);
    return { clearHours: clearHours, hours: hours, labor: labor, material: material, raw: raw, price: price,
      minApplied: price > raw, contractVisit: contractVisit, season: season,
      monthly: months > 0 ? season / months : 0 };
  }
  // Auto repair: the hourly labor rate a shop needs to cover costs and profit.
  function shopRate(o) {
    var hoursAvail = num(o.techs) * num(o.billableHours);
    var need = num(o.overhead) + num(o.techs) * num(o.techPay) + num(o.profit);
    return { hoursAvail: hoursAvail, monthlyNeed: need, rate: hoursAvail > 0 ? need / hoursAvail : 0 };
  }
  // Auto repair: price for one job (labor + parts + shop supplies + sublet + tax on parts).
  function autoJob(o) {
    var labor = num(o.hours) * num(o.rate);
    var parts = num(o.parts) * (1 + num(o.markupPct) / 100);
    var supplies = labor * num(o.suppliesPct) / 100;
    var sublet = num(o.sublet);
    var subtotal = labor + parts + supplies + sublet;
    var tax = parts * num(o.taxPct) / 100;
    return { labor: labor, parts: parts, partsProfit: parts - num(o.parts), supplies: supplies,
      sublet: sublet, subtotal: subtotal, tax: tax, total: subtotal + tax };
  }
  // Window tint: film area from a list of windows {qty,w,h} in inches, then price from cost and margin.
  function tintPrice(o) {
    var area = 0, count = 0;
    (o.windows || []).forEach(function (w) {
      var q = num(w.qty); area += q * num(w.w) * num(w.h) / 144; count += q;
    });
    var billed = area * (1 + num(o.wastePct) / 100);
    var film = billed * num(o.filmPerSqft);
    var minutes = num(o.setupMin) + count * (num(o.minPerWindow) + num(o.removeMin));
    var labor = minutes / 60 * num(o.rate);
    var cost = film + labor + num(o.consumables);
    var m = num(o.marginPct);
    if (m >= 100) return { error: 'Margin must be under 100%.' };
    var raw = cost / (1 - m / 100);
    var price = Math.max(raw, num(o.minimum));
    return { area: area, billed: billed, count: count, film: film, minutes: minutes, labor: labor,
      cost: cost, raw: raw, price: price, minApplied: price > raw, profit: price - cost,
      perSqft: area > 0 ? price / area : 0 };
  }
  // House cleaning price per visit from home size, cleaning speed, team size and add-ons.
  function cleaningPrice(o) {
    var sqft = num(o.sqft), speed = num(o.sqftPerHour), team = Math.max(num(o.cleaners), 1);
    var cleanerHours = speed > 0 ? sqft / speed : 0;
    var onSiteHours = cleanerHours / team;
    var addOnHours = 0, addOnFees = 0;
    (o.addons || []).forEach(function (a) {
      addOnHours += num(a.qty) * num(a.minutes) / 60; addOnFees += num(a.qty) * num(a.fee);
    });
    var totalCleanerHours = (cleanerHours + addOnHours) * (1 + num(o.conditionPct) / 100);
    var labor = totalCleanerHours * num(o.rate);
    var raw = labor + num(o.supplies) + num(o.travel) + addOnFees;
    var price = Math.max(raw, num(o.minimum));
    var recurring = price * (1 - num(o.discountPct) / 100);
    return { cleanerHours: cleanerHours, onSiteHours: onSiteHours, totalCleanerHours: totalCleanerHours,
      teamHours: totalCleanerHours / team, labor: labor, addOnFees: addOnFees, raw: raw, price: price,
      minApplied: price > raw, recurring: recurring, month: recurring * num(o.visitsPerMonth),
      perSqft: sqft > 0 ? price / sqft : 0 };
  }

  var api = { jobPrice: jobPrice, marginFromMarkup: marginFromMarkup, markupFromMargin: markupFromMargin,
    mortgagePayment: mortgagePayment, rentalCashFlow: rentalCashFlow, daysInMonth: daysInMonth,
    proratedRent: proratedRent, round2: round2,
    lateFee: lateFee, mowingPrice: mowingPrice, depositReturn: depositReturn,
    lawnPrice: lawnPrice, snowPrice: snowPrice, shopRate: shopRate, autoJob: autoJob,
    tintPrice: tintPrice, cleaningPrice: cleaningPrice };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.SOT = api;
})(this);
