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

  var api = { jobPrice: jobPrice, marginFromMarkup: marginFromMarkup, markupFromMargin: markupFromMargin,
    mortgagePayment: mortgagePayment, rentalCashFlow: rentalCashFlow, daysInMonth: daysInMonth,
    proratedRent: proratedRent, round2: round2 };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.SOT = api;
})(this);
