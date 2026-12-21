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

// Late fee: 5% of 1200 after 5 grace days, 8 days late -> 60
var lf = S.lateFee({rent:1200,pct:5,graceDays:5,daysLate:8});
eq('late 5% fee', lf.fee, 60); eq('late total due', lf.total, 1260);
eq('late inside grace', S.lateFee({rent:1200,pct:5,graceDays:5,daysLate:5}).fee, 0);
// $50 flat + $10/day after 3 grace days, 10 days late -> 50 + 70 = 120; with 5% cap -> 60
eq('late flat+daily', S.lateFee({rent:1200,flat:50,daily:10,graceDays:3,daysLate:10}).fee, 120);
var lc = S.lateFee({rent:1200,flat:50,daily:10,graceDays:3,daysLate:10,capPct:5});
eq('late capped at 5%', lc.fee, 60); console.log('late capped flag:', lc.capped ? 'PASS' : 'FAIL');
// Lesser of $50 or 5% (rent 1200 -> 60) -> 50
eq('late lesser of $50/5%', S.lateFee({rent:1200,pct:5,graceDays:5,daysLate:6,capFlat:50,capPct:5}).fee, 50);
// Mowing: 3 acres, 2.42 ac/hr, 0.5 trim, 0.25 travel, $75/hr -> 1.98967 h, $149.23, $49.74/acre
var mw = S.mowingPrice({acres:3,acresPerHour:2.42,trimHours:0.5,travelHours:0.25,rate:75});
eq('mow hours', mw.hours, 1.989669, 0.0001); eq('mow price', mw.price, 149.23, 0.01); eq('mow per acre', mw.perAcre, 49.74, 0.01);
// Minimum charge: 0.25 ac at 1.55 ac/hr + 0.25 + 0.25 at $60 -> $39.68, minimum $45 wins
var mm = S.mowingPrice({acres:0.25,acresPerHour:1.55,trimHours:0.25,travelHours:0.25,rate:60,minimum:45});
eq('mow raw small lot', mm.raw, 39.68, 0.01); eq('mow minimum applied', mm.price, 45);
// 20% slope surcharge on $100 of time -> $120
eq('mow surcharge', S.mowingPrice({acres:1,acresPerHour:1,rate:100,surchargePct:20}).price, 120);
// Deposit: 1500 - (125 + 240 + 80) = 1055 back
var dr = S.depositReturn(1500,[125,240,80,0]);
eq('deposit deductions', dr.deductions, 445); eq('deposit refund', dr.refund, 1055);
// Deposit 1000, unpaid rent 1200 + cleaning 150 -> tenant owes 350
var d2 = S.depositReturn(1000,[1200,150]); eq('deposit refund zero', d2.refund, 0); eq('deposit tenant owes', d2.tenantOwes, 350);
// 10 and 10 overhead and profit -> 21% markup -> 17.355% margin
eq('10 and 10 margin', S.marginFromMarkup(21), 17.355372, 0.0001);
// ---- Pricing calculators (hand-calculated) ----
// Lawn: 10,000 sq ft at 15,000/hr = 0.6667 h; +35 min = 1.25 h; x $60 = $75; +$3 fuel = $78; weekly 10% off = $70.20; 26 visits = $1,825.20; $7.80 per 1,000 sq ft
var lp = S.lawnPrice({sqft:10000,sqftPerHour:15000,trimMin:15,cleanupMin:10,travelMin:10,rate:60,fuel:3,minimum:40,discountPct:10,visits:26});
eq('lawn hours', lp.hours, 1.25, 0.0001); eq('lawn price', lp.price, 78); eq('lawn weekly price', lp.recurring, 70.2); eq('lawn season', lp.season, 1825.2); eq('lawn per 1000 sqft', lp.per1000, 7.8);
// Tiny lawn: 2,000 sq ft, 0.133 h + 0.5 h at $60 = $38 -> minimum $40 wins; 20% surcharge on $100 time -> $120
eq('lawn minimum applied', S.lawnPrice({sqft:2000,sqftPerHour:15000,trimMin:15,cleanupMin:5,travelMin:10,rate:60,minimum:40}).price, 40);
eq('lawn surcharge', S.lawnPrice({sqft:15000,sqftPerHour:15000,rate:100,surchargePct:20}).price, 120);
eq('lawn zero speed safe', S.lawnPrice({sqft:1000,sqftPerHour:0,rate:60}).price, 0);
// Snow: 1800/6000 = 0.3 h + 20 min = 0.6333 h x $75 = $47.50 + $10 = $57.50; contract 10% off = $51.75; 12 pushes = $621; 4 months = $155.25
var sn = S.snowPrice({sqft:1800,sqftPerHour:6000,setupMin:10,travelMin:10,rate:75,equipment:10,minimum:35,contractDiscountPct:10,pushes:12,months:4});
eq('snow price', sn.price, 57.5); eq('snow contract visit', sn.contractVisit, 51.75); eq('snow season', sn.season, 621); eq('snow monthly', sn.monthly, 155.25);
// Snow: ice melt $20 at 25% markup = $25; 50% deep-snow surcharge on $47.50 labor = $71.25; total with $10 equipment = $106.25
eq('snow deep + ice melt', S.snowPrice({sqft:1800,sqftPerHour:6000,setupMin:10,travelMin:10,rate:75,equipment:10,material:20,materialMarkupPct:25,deepPct:50}).price, 106.25);
eq('snow minimum applied', S.snowPrice({sqft:300,sqftPerHour:6000,rate:60,minimum:35}).price, 35);
// Auto shop rate: (12000 + 2x6500 + 5000) / (2x120) = 30000/240 = $125/h
var sr = S.shopRate({overhead:12000,techs:2,techPay:6500,profit:5000,billableHours:120});
eq('shop monthly need', sr.monthlyNeed, 30000); eq('shop hours', sr.hoursAvail, 240); eq('shop rate', sr.rate, 125);
eq('shop rate zero hours safe', S.shopRate({overhead:1000,techs:0,billableHours:100}).rate, 0);
// Auto job: labor 2.5 x 125 = 312.50; parts 180 x 1.40 = 252; supplies 5% of labor = 15.625; total 580.125
var aj = S.autoJob({hours:2.5,rate:125,parts:180,markupPct:40,suppliesPct:5});
eq('auto labor', aj.labor, 312.5); eq('auto parts', aj.parts, 252); eq('auto supplies', aj.supplies, 15.625); eq('auto total', aj.total, 580.125); eq('auto parts profit', aj.partsProfit, 72);
// With sublet $100 and 8% tax on parts (252 x 0.08 = 20.16): 580.125 + 100 + 20.16 = 700.285
eq('auto sublet + tax', S.autoJob({hours:2.5,rate:125,parts:180,markupPct:40,suppliesPct:5,sublet:100,taxPct:8}).total, 700.285, 0.0001);
// Tint: 2 windows of 30x24 in = 10 sq ft of glass
var tw=[{qty:2,w:30,h:24}];
var tp = S.tintPrice({windows:tw,filmPerSqft:4,wastePct:20,setupMin:30,minPerWindow:15,removeMin:0,rate:40,consumables:10,marginPct:50,minimum:0});
// film 12 sq ft x $4 = $48; minutes 30 + 2x15 = 60 -> $40 labor; cost 48+40+10 = 98; price 98/0.5 = 196; profit 98; $19.60 per sq ft
eq('tint area', tp.area, 10); eq('tint billed area', tp.billed, 12); eq('tint film', tp.film, 48); eq('tint labor', tp.labor, 40);
eq('tint cost', tp.cost, 98); eq('tint price', tp.price, 196); eq('tint profit', tp.profit, 98); eq('tint per sqft', tp.perSqft, 19.6);
eq('tint minimum applied', S.tintPrice({windows:tw,filmPerSqft:4,wastePct:20,setupMin:30,minPerWindow:15,rate:40,consumables:10,marginPct:50,minimum:250}).price, 250);
console.log('tint margin 100 error:', S.tintPrice({windows:tw,marginPct:100}).error ? 'PASS' : 'FAIL');
eq('tint removal adds time', S.tintPrice({windows:tw,filmPerSqft:0,setupMin:0,minPerWindow:15,removeMin:15,rate:60,marginPct:0}).labor, 60);
// Cleaning: 1800 / 350 = 5.142857 cleaner-hours x $35 = $180 + 5 + 5 = $190; recurring 10% off = $171; 2/month = $342; 2 cleaners -> 2.5714 h on site
var cl = S.cleaningPrice({sqft:1800,sqftPerHour:350,cleaners:2,rate:35,supplies:5,travel:5,minimum:90,discountPct:10,visitsPerMonth:2,addons:[]});
eq('clean price', cl.price, 190); eq('clean recurring', cl.recurring, 171); eq('clean month', cl.month, 342); eq('clean team hours', cl.teamHours, 2.571429, 0.0001); eq('clean per sqft', cl.perSqft, 0.105556, 0.0001);
// Add-ons: 1 oven (30 min, $35) + 5 windows (5 min, $4) = 55 min = 0.9167 h x $35 = $32.08 labor, $55 fees. Base 180 + 32.0833 + 55 + 10 = 277.0833
var ca = S.cleaningPrice({sqft:1800,sqftPerHour:350,cleaners:2,rate:35,supplies:5,travel:5,addons:[{qty:1,minutes:30,fee:35},{qty:5,minutes:5,fee:4}]});
eq('clean addon fees', ca.addOnFees, 55); eq('clean with add-ons', ca.price, 277.0833, 0.001);
// Heavy condition +50% on 180 labor = 270 + 10 = 280
eq('clean condition surcharge', S.cleaningPrice({sqft:1800,sqftPerHour:350,cleaners:2,rate:35,supplies:5,travel:5,conditionPct:50}).price, 280);
eq('clean minimum applied', S.cleaningPrice({sqft:500,sqftPerHour:350,cleaners:1,rate:35,minimum:90}).price, 90);

// ---- Pricing pages exist, are wired up, and only link live products ----
var fs = require('fs'), path = require('path');
var root = path.join(__dirname, '..');
var cfg = JSON.parse(fs.readFileSync(path.join(root, 'tools', 'site_config.json'), 'utf8'));
var calcPages = ['lawn-mowing-price-calculator.html','snow-removal-price-calculator.html','auto-repair-labor-rate-calculator.html','window-tint-price-calculator.html','house-cleaning-price-calculator.html'];
var indexHtml = fs.readFileSync(path.join(root,'index.html'),'utf8'), sitemap = fs.readFileSync(path.join(root,'sitemap.xml'),'utf8');
function ok(name, cond) { console.log((cond ? 'PASS ' : 'FAIL ') + name); cond ? pass++ : fail++; }
calcPages.forEach(function (f) {
  var h = fs.readFileSync(path.join(root, f), 'utf8');
  ok(f + ' has calculator + calc.js', /id="out/.test(h) && h.indexOf('src="calc.js"') > 0);
  ok(f + ' has GoatCounter snippet', h.indexOf('data-goatcounter="https://simpleownertools.goatcounter.com/count"') > 0);
  ok(f + ' has FAQ + canonical', h.indexOf('FAQPage') > 0 && h.indexOf('rel="canonical"') > 0);
  var links = h.match(/<a [^>]*href="https:\/\/simpleownertools\.gumroad\.com[^"]*"[^>]*>/g) || [];
  ok(f + ' tags Gumroad clicks with the pin campaign', h.indexOf('sot_c') > 0);
  ok(f + ' tags Gumroad clicks with the pin campaign', h.indexOf('sot_c') > 0);
  ok(f + ' every Gumroad link has a click name', links.length > 0 && links.every(function (a) { return /data-goatcounter-click="gumroad-[a-z0-9-]+"/.test(a); }));
  ok(f + ' in index and sitemap', indexHtml.indexOf('href="' + f + '"') > 0 && sitemap.indexOf('/' + f + '</loc>') > 0);
  ok(f + ' no personal or location mentions', !/brett|atlantic|iowa|keegan/i.test(h));
  if (!cfg.dec1_products_live) ok(f + ' links no Dec 1 products yet', !/auto-repair-forms-pack|cleaning-business-forms-pack|job-bid-tracker-pro|price-jobs-to-profit|custom-spreadsheet-build/.test(h));
});
// ---- Holiday party-game pages: wired up, link the paid pack, give away only ONE sample game ----
[['christmas-party-games-printable.html','oinjga',[/ANSWER KEY/i.source,'Ebenezer','Tchaikovsky','MISTLETOE','Something on a tree','favorite Christmas treat']],
 ['new-years-eve-party-games-printable.html','ohlrwz',['Stack 10 plastic cups','Unwrap a candy','Something I will learn','A New Year\'s resolution']]].forEach(function (x) {
  var f = x[0], h = fs.readFileSync(path.join(root, f), 'utf8');
  ok(f + ' has GoatCounter snippet', h.indexOf('data-goatcounter="https://simpleownertools.goatcounter.com/count"') > 0);
  ok(f + ' has FAQ + canonical', h.indexOf('FAQPage') > 0 && h.indexOf('rel="canonical"') > 0);
  ok(f + ' tags Gumroad clicks with the pin campaign', h.indexOf('sot_c') > 0);
  var links = h.match(/<a [^>]*href="https:\/\/simpleownertools\.gumroad\.com[^"]*"[^>]*>/g) || [];
  ok(f + ' every Gumroad link has a click name', links.length > 0 && links.every(function (a) { return /data-goatcounter-click="gumroad-[a-z0-9-]+"/.test(a); }));
  ok(f + ' links the paid pack with a click name', h.indexOf('/l/' + x[1] + '" data-goatcounter-click="gumroad-' + x[1] + '"') > 0);
  ok(f + ' shows the $6.99 price', h.indexOf('$6.99') > 0);
  ok(f + ' does not copy other pack games (paid content)', x[2].slice(1).every(function (t) { return h.indexOf(t) < 0; }));
  ok(f + ' in index and sitemap', indexHtml.indexOf('href="' + f + '"') > 0 && sitemap.indexOf('/' + f + '</loc>') > 0);
  ok(f + ' no personal or location mentions', !/brett|atlantic|iowa|keegan/i.test(h));
  ok(f + ' preview image exists', fs.existsSync(path.join(root, 'img', f.replace('-printable.html', '-whats-inside.jpg'))));
});
// ---- Privacy policy: public page for the Pinterest developer app URL ----
var privacy = fs.readFileSync(path.join(root, 'privacy.html'), 'utf8');
ok('privacy policy linked from the homepage footer', /<footer>[\s\S]*href="privacy\.html">Privacy Policy<\/a>/.test(indexHtml));
ok('privacy policy in sitemap', sitemap.indexOf('/privacy.html</loc>') > 0 && sitemap.indexOf('<lastmod>2026-12-21</lastmod>') > 0);
ok('privacy policy uses the site header, footer, and stylesheet', privacy.indexOf('<header class="site">') > 0 && privacy.indexOf('<footer>') > 0 && privacy.indexOf('href="style.css"') > 0);
ok('privacy policy states browser-only tools, GoatCounter, Gumroad, and own-account Pinterest',
  /run in your browser/.test(privacy) && /do not require an account/.test(privacy) &&
  /GoatCounter/.test(privacy) && /cookie-free/.test(privacy) &&
  /simpleownertools\.gumroad\.com/.test(privacy) && /Gumroad's privacy policy/.test(privacy) &&
  /@simpleownertools/.test(privacy) && /does not collect, store, or share third-party Pinterest user data/.test(privacy));
ok('privacy policy has the contact email and effective date', privacy.indexOf('mailto:brettkeegan0-3rd5gx@mail.grokbot.com') > 0 && privacy.indexOf('Effective December 21, 2026') > 0);
ok('privacy policy local links resolve', ['style.css','index.html','job-price-margin-calculator.html','rental-cash-flow-calculator.html','prorated-rent-calculator.html'].every(function (f) {
  return fs.existsSync(path.join(root, f));
}));
console.log('\n' + pass + ' passed, ' + fail + ' failed');
process.exit(fail ? 1 : 0);
