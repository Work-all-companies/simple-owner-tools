// Run: node tests/test-math.js  — checks calc.js against hand-calculated cases.
var S = require('../calc.js');
var pass = 0, fail = 0;
function eq(name, got, want, tol) {
  tol = tol === undefined ? 0.005 : tol;
  var ok = Math.abs(got - want) <= tol;
  console.log((ok ? 'PASS ' : 'FAIL ') + name + ': got ' + (+got).toFixed(4) + ', want ' + want);
  ok ? pass++ : fail++;
}
// Job price: 1200 + 10*50 = 1700; +10% = 1870; /0.70 = 2671.428571
var j = S.jobPrice({materials:1200,hours:10,rate:50,other:0,overheadPct:10,marginPct:30});
eq('job labor', j.labor, 500); eq('job cost', j.cost, 1870);
eq('job price', j.price, 2671.428571, 0.0001); eq('job profit', j.profit, 801.428571, 0.0001);
eq('job margin %', j.marginPct, 30); eq('job markup %', j.markupPct, 42.857143, 0.0001);
// No overhead, 0% margin -> price = cost
var j0 = S.jobPrice({materials:100,hours:2,rate:25,other:50,overheadPct:0,marginPct:0});
eq('job zero-margin price', j0.price, 200);
// Margin 50% on 1000 -> 2000, markup 100%
var j5 = S.jobPrice({materials:1000,marginPct:50});
eq('job 50% margin price', j5.price, 2000); eq('job 50% margin markup', j5.markupPct, 100);
console.log('job margin >=100 error:', S.jobPrice({materials:1,marginPct:100}).error ? 'PASS' : 'FAIL');
// Converters: 50% markup = 33.333% margin; 25% margin = 33.333% markup; 30% markup = 23.0769% margin
eq('markup50->margin', S.marginFromMarkup(50), 33.333333, 0.0001);
eq('margin25->markup', S.markupFromMargin(25), 33.333333, 0.0001);
eq('markup30->margin', S.marginFromMarkup(30), 23.076923, 0.0001);
// Mortgage: 160000 @6% 30y = 959.28 (published amortization tables); 100000 @0% 10y = 833.33
eq('mortgage 160k 6% 30y', S.mortgagePayment(160000,6,30), 959.28, 0.01);
eq('mortgage 200k 7% 30y', S.mortgagePayment(200000,7,30), 1330.60, 0.01);
eq('mortgage 0% rate', S.mortgagePayment(100000,0,10), 833.3333, 0.001);
// Rental example: rent 1800, vac 5% -> 1710; mgmt 8% of 1710 = 136.80; exp 526.80; NOI 1183.20; pay 959.28; CF 223.92
var r = S.rentalCashFlow({rent:1800,vacancyPct:5,tax:200,insurance:100,repairs:90,mgmtPct:8,loan:160000,ratePct:6,years:30,price:200000,cashInvested:45000});
eq('rent collected', r.collected, 1710); eq('rent expenses', r.expenses, 526.80);
eq('rent NOI', r.noi, 1183.20); eq('rent cash flow /mo', r.cashFlow, 223.92, 0.01);
eq('rent cash flow /yr', r.cashFlowYear, 2687.03, 0.005);
eq('cap rate %', r.capRatePct, 7.0992); eq('cash-on-cash %', r.cashOnCashPct, 5.9712, 0.001);
// Entered payment overrides loan: payment 1000 -> CF 183.20
var r2 = S.rentalCashFlow({rent:1800,vacancyPct:5,tax:200,insurance:100,repairs:90,mgmtPct:8,payment:1000,loan:160000,ratePct:6,years:30});
eq('rent entered payment CF', r2.cashFlow, 183.20);
console.log('no price -> cap rate blank:', r2.capRatePct === null ? 'PASS' : 'FAIL');
// Prorated: 1200, move-in 2026-09-20 -> 11 days: 440.00 / 433.97 / 440.00
var p = S.proratedRent(1200,'2026-09-20','in');
eq('pro in days', p.days, 11); eq('pro in actual', p.actual, 440.00); eq('pro in 365', p.y365, 433.97); eq('pro in 360', p.y360, 440.00);
// Move-out 2027-02-10 -> 10 days of 28: 428.57 / 394.52 / 400.00
var q = S.proratedRent(1200,'2027-02-10','out');
eq('pro out dim', q.daysInMonth, 28); eq('pro out days', q.days, 10);
eq('pro out actual', q.actual, 428.57); eq('pro out 365', q.y365, 394.52); eq('pro out 360', q.y360, 400.00);
// Leap year Feb 2028, move-in 15th -> 15 of 29 days: 620.69
var l = S.proratedRent(1200,'2028-02-15','in');
eq('leap dim', l.daysInMonth, 29); eq('leap days', l.days, 15); eq('leap actual', l.actual, 620.69);
// 31-day month move-in on the 1st = full rent by days-in-month method
eq('full month actual', S.proratedRent(1500,'2026-12-01','in').actual, 1500);
console.log('bad date error:', S.proratedRent(1200,'2026-02-30','in').error ? 'PASS' : 'FAIL');
console.log('\n' + pass + ' passed, ' + fail + ' failed');
process.exit(fail ? 1 : 0);
