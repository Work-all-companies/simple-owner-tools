# Second batch of how-to pages (exec'd from gen.py, which provides page, field, btn, STORE, BASE, soon, html, json).
def L(slug): return f"{STORE}/l/{slug}"
MONEY_JS = r"""var $=function(i){return document.getElementById(i)};
var money=function(n){return (n<0?'-':'')+'$'+Math.abs(n).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2})};
"""
def article(out, h1, desc):
    return {"@context":"https://schema.org","@type":"Article","headline":h1,"description":desc,"url":BASE+out,
            "datePublished":"2026-11-30","dateModified":"2026-11-30",
            "author":{"@type":"Organization","name":"Simple Owner Tools"},"publisher":{"@type":"Organization","name":"Simple Owner Tools"}}
TAG = '<p style="color:#5b6775;margin-top:0">Guide &middot; Simple Owner Tools</p>'
BACK = '<p><a href="./">&larr; All free calculators and guides</a></p>'
NEW_GUIDES = []

# ---------- 1. Late fees on rent ----------
out="how-to-calculate-late-fees-on-rent.html"
h1="How to Calculate Late Fees on Rent (With Free Calculator)"
desc="How to calculate a late fee on rent: flat fee, percent of rent, or daily fee after a grace period, plus common state caps. Free late fee calculator included."
body=f'''{TAG}
<div class="card answer"><strong>Quick answer:</strong> a rent late fee is whatever your lease says, applied only after the grace period ends. The three common ways are a <strong>flat fee</strong> (for example $50), a <strong>percent of rent</strong> (5% of $1,200 = $60), or a <strong>daily fee</strong> for each day late after the grace period. If your state caps late fees, the fee can't go over the cap. Many caps are 5% of rent.</div>
<div class="card"><h2 style="margin-top:0">Late fee calculator</h2><div class="grid">
{field("rent","Monthly rent $","1200")}
{field("daysLate","Days late","8","(days after the due date)")}
{field("graceDays","Grace period (days)","5","(no fee during these days)")}
{field("flat","Flat late fee $","0")}
{field("pct","Percent of rent %","5")}
{field("daily","Daily fee $","0","(per day late after the grace period)")}
{field("capFlat","Cap: no more than $","","(optional)")}
{field("capPct","Cap: no more than % of rent","","(optional)")}
</div></div>
<div class="card results" aria-live="polite"><table id="out"></table></div>
<h2>Step by step</h2>
<ol><li><strong>Read the lease.</strong> The late fee and grace period have to be written in the lease. If they aren't there, you generally can't add one mid-lease.</li>
<li><strong>Count days late.</strong> Rent due on the 1st and paid on the 9th is 8 days late.</li>
<li><strong>Check the grace period.</strong> If the rent came in during the grace period, the fee is $0.</li>
<li><strong>Apply the fee type:</strong> flat amount, percent of the monthly rent, or a daily amount times the days late after the grace period.</li>
<li><strong>Apply any cap</strong> from your state or city, then write the fee on the tenant's ledger and receipt.</li></ol>
<h2>Examples</h2>
<table class="data"><tr><th>Lease terms</th><th>Rent / days late</th><th>Late fee</th></tr>
<tr><td>5% after a 5-day grace period</td><td>$1,200 / 8 days</td><td>$60.00</td></tr>
<tr><td>5% after 5 days</td><td>$1,200 / 5 days</td><td>$0 (still in grace)</td></tr>
<tr><td>$50 + $10 a day after 3 days</td><td>$1,200 / 10 days</td><td>$50 + 7 × $10 = $120.00</td></tr>
<tr><td>Same, with a 5% cap</td><td>$1,200 / 10 days</td><td>$60.00 (capped)</td></tr>
<tr><td>5%, but no more than $50</td><td>$1,200 / 6 days</td><td>$50.00</td></tr></table>
<h2>Some state rules (check yours)</h2>
<p>About a third of states set a cap or a required grace period by law. In the rest, the fee must be in the lease and "reasonable." A few examples from state statutes:</p>
<table class="data"><tr><th>State</th><th>Cap</th><th>Grace period</th></tr>
<tr><td>New York</td><td>$50 or 5% of monthly rent, whichever is less</td><td>5 days</td></tr>
<tr><td>Colorado</td><td>$50 or 5% of past-due rent, whichever is greater</td><td>7 days</td></tr>
<tr><td>North Carolina</td><td>$15 or 5% of monthly rent, whichever is greater</td><td>5 days</td></tr>
<tr><td>Maine</td><td>4% of monthly rent</td><td>15 days</td></tr>
<tr><td>Texas</td><td>Presumed reasonable up to 12% (4 or fewer units) or 10% (more units)</td><td>2 full days</td></tr></table>
<p class="sources">Sources: N.Y. Real Prop. Law § 238-a; Colo. Rev. Stat. § 38-12-105; N.C. Gen. Stat. § 42-46; 14 M.R.S. § 6028; Tex. Prop. Code § 92.019. Laws change and cities can add rules, so check the current statute and local ordinances.</p>
<div class="card cta"><strong>Track rent, late fees and deposits for every unit.</strong> Rent Tracker Pro has a late fee and deposit column for each unit and shows who is paid, partial or late this month.<br>{btn(L("landlord-rent-tracker-pro"),"Rent Tracker Pro")}{btn(L("landlord-rent-tracker"),"Landlord Rent Tracker",True)}</div>
<p>Tenant moving in mid-month? Use the free <a href="prorated-rent-calculator.html">Prorated Rent Calculator</a>.</p>
{BACK}'''
faqs=[("How do you calculate a late fee on rent?","Use the method in the lease. For a percent fee, multiply the monthly rent by the percent (5% of $1,200 is $60). For a daily fee, multiply the daily amount by the days late after the grace period. Charge nothing if rent arrives within the grace period."),
("What is a normal late fee for rent?","Many leases use 5% of the monthly rent or a flat $50 to $100. Several states cap late fees at 5%, and some cap them lower or set a dollar limit."),
("Can a landlord charge a late fee without a grace period?","It depends on the state. Some states require a grace period (for example 5 days in New York and 7 days in Colorado). Where the law sets none, the lease controls."),
("Can late fees be charged every day?","Some leases use a daily fee after the grace period. Many states with caps limit the total, and some allow only one late fee per late payment. Check your state law."),
("Is a late fee part of rent?","Not always. Some states say a late fee is not rent, and unpaid late fees can't be the only reason for an eviction in some places. Keep late fees as a separate line on your ledger.")]
js=MONEY_JS+r"""function run(){var r=SOT.lateFee({rent:$('rent').value,daysLate:$('daysLate').value,graceDays:$('graceDays').value,flat:$('flat').value,pct:$('pct').value,daily:$('daily').value,capFlat:$('capFlat').value,capPct:$('capPct').value});
$('out').innerHTML=(r.inGrace?'<tr><td colspan="2">Still inside the grace period, so no late fee.</td></tr>':'')+'<tr class="big"><td>Late fee</td><td>'+money(r.fee)+'</td></tr><tr><td>Total due with rent</td><td>'+money(r.total)+'</td></tr>'+(r.capped?'<tr><td colspan="2">The cap you entered lowered the fee.</td></tr>':'');}
document.querySelectorAll('input').forEach(function(e){e.addEventListener('input',run)});run();"""
NEW_GUIDES.append((out,"How to Calculate Late Fees on Rent + Free Calculator | Simple Owner Tools",desc,h1,body,faqs,js))

# ---------- 2. Lawn mowing per acre ----------
out="lawn-mowing-price-per-acre.html"
h1="How Much to Charge for Lawn Mowing per Acre (2026)"
desc="How much to charge for mowing per acre: typical 2026 rates of $50 to $200 an acre, why big properties cost less per acre, and a free calculator based on your mowing time."
body=f'''{TAG}
<div class="card answer"><strong>Quick answer:</strong> most lawn services charge about <strong>$50 to $200 per acre per mow</strong>. A typical 1-acre yard runs about $150–$200 a visit. The per-acre price drops on bigger properties, to roughly $75–$200 an acre for 1–5 acres and $50–$150 for 5–15 acres. Set your own price from how long the job takes: <strong>(mowing hours + trim and blow time + travel) × your hourly rate</strong>, with a minimum charge.</div>
<div class="card"><h2 style="margin-top:0">Mowing price calculator</h2><div class="grid">
{field("acres","Acres to mow","3")}
{field("acresPerHour","Acres you mow per hour","2.42","(48in deck ≈ 1.5, 60in ≈ 2.4)")}
{field("trimHours","Trim, edge and blow (hours)","0.5")}
{field("travelHours","Travel and setup (hours)","0.25")}
{field("rate","Your hourly rate $","75","(covers labor, fuel, gear, profit)")}
{field("surchargePct","Extra for slopes or tall grass %","0","(often 20–30%)")}
{field("minimum","Minimum charge per visit $","0")}
</div></div>
<div class="card results" aria-live="polite"><table id="out"></table></div>
<h2>Typical prices by lawn size</h2>
<table class="data"><tr><th>Lawn size</th><th>Typical price per mow</th></tr>
<tr><td>¼ acre</td><td>$25–$60</td></tr><tr><td>½ acre</td><td>$50–$75</td></tr><tr><td>1 acre</td><td>$150–$200</td></tr>
<tr><td>2 acres</td><td>$250–$350</td></tr><tr><td>5 acres</td><td>$450–$650</td></tr></table>
<p class="sources">Ranges from 2026 pricing guides by Jobber, Angi and FieldCamp. Your local market can be higher or lower.</p>
<h2>How to set your price per acre</h2>
<ol><li><strong>Time your mower.</strong> Open-turf speed depends mostly on deck width. Roughly: 48-inch ≈ 1.5 acres an hour, 60-inch ≈ 2.4, 72-inch ≈ 3.5.</li>
<li><strong>Add the time that isn't mowing:</strong> trimming, edging, blowing, gates and drive time.</li>
<li><strong>Multiply by your hourly rate.</strong> Many solo operators need $50–$75 an hour to cover fuel, equipment, insurance and profit.</li>
<li><strong>Add for hard jobs:</strong> slopes, lots of obstacles, or overgrown grass often add 20–30%.</li>
<li><strong>Set a minimum</strong> so small yards still pay for the stop.</li></ol>
<h2>Example</h2>
<p class="example">3 open acres with a 60-inch mower (2.42 acres an hour): 1.24 hours mowing + 0.5 hours trimming and blowing + 0.25 hours travel = 1.99 hours. At $75 an hour that's <strong>$149.23 a visit, or $49.74 per acre</strong>. The same 3 acres with a 48-inch mower takes about 40 minutes longer, so quote from the mower you'll actually use.</p>
<div class="card cta"><strong>Quote it, log it, bill it.</strong> The Lawn Care Business Forms Pack has an estimate, visit log, invoice and receipt that add up the totals for you.<br>{btn(L("lawn-care-forms-pack"),"Lawn Care Forms Pack")}</div>
<p>Pricing a regular residential lawn? Try the <a href="lawn-mowing-price-calculator.html">Lawn Mowing Price Calculator</a>, which works from square feet. For other jobs, try the free <a href="job-price-margin-calculator.html">Job Price &amp; Margin Calculator</a>.</p>
{BACK}'''
faqs=[("How much should I charge to mow an acre?","About $50 to $200 per acre per mow is typical. Around $150 to $200 is common for a single 1-acre yard, and the per-acre price usually goes down as the property gets bigger."),
("How much should I charge to mow 2 acres?","Typical 2026 guides put 2 acres at roughly $250 to $350 a mow. Check it against your own time: mowing hours plus trimming and travel, times your hourly rate."),
("How long does it take to mow an acre?","On open turf, roughly 15 to 40 minutes of mowing per acre depending on deck width, plus trimming, blowing and travel. Many full-service visits run 1 to 2 hours per acre."),
("Should I charge by the acre or by the hour?","Per-acre pricing is quick for big open lots. Hourly or time-based pricing works better for yards with lots of trimming, slopes or obstacles. Many crews quote a per-visit price worked out from their time."),
("Should I give a discount for weekly mowing?","Many crews charge weekly contract customers about 10% to 15% less than one-time visits, because the grass is shorter and the route is planned.")]
js=MONEY_JS+r"""function run(){var r=SOT.mowingPrice({acres:$('acres').value,acresPerHour:$('acresPerHour').value,trimHours:$('trimHours').value,travelHours:$('travelHours').value,rate:$('rate').value,surchargePct:$('surchargePct').value,minimum:$('minimum').value});
$('out').innerHTML='<tr><td>Mowing time</td><td>'+r.mowHours.toFixed(2)+' hours</td></tr><tr><td>Total time on the job</td><td>'+r.hours.toFixed(2)+' hours</td></tr><tr class="big"><td>Price per visit</td><td>'+money(r.price)+'</td></tr><tr><td>Price per acre</td><td>'+money(r.perAcre)+'</td></tr>'+(r.minApplied?'<tr><td colspan="2">Your minimum charge was used.</td></tr>':'');}
document.querySelectorAll('input').forEach(function(e){e.addEventListener('input',run)});run();"""
NEW_GUIDES.append((out,"How Much to Charge for Lawn Mowing per Acre + Calculator | Simple Owner Tools",desc,h1,body,faqs,js))

# ---------- 3. Markup vs margin for contractors ----------
out="markup-vs-margin-for-contractors.html"
h1="Markup vs Margin for Contractors: Chart and Converter"
desc="Markup vs margin for contractors explained: a 50% markup is only a 33% margin. Free markup to margin chart, converter, and the 10 and 10 overhead and profit math."
mk=[10,15,20,25,30,33.33,40,50,60,75,100]
rows="".join(f"<tr><td>{m:g}%</td><td>{m/(100+m)*100:.1f}%</td><td>${1000*(1+m/100):,.0f}</td></tr>" for m in mk)
body=f'''{TAG}
<div class="card answer"><strong>Quick answer:</strong> <strong>markup</strong> is profit as a percent of your <em>cost</em>. <strong>Margin</strong> is profit as a percent of the <em>price</em>. They are not the same number: a 50% markup is only a 33.3% margin. To hit a target margin, divide cost by (1 − margin). For a 30% margin on a $10,000 job cost, charge $10,000 ÷ 0.70 = <strong>$14,285.71</strong>, not $13,000.</div>
<div class="card"><h2 style="margin-top:0">Markup ↔ margin converter</h2><div class="grid">
{field("cvMarkup","Markup %","50")}
<div><label>Same as margin of</label><p id="cvMarginOut" style="font-weight:700;font-size:1.15rem;margin:8px 0"></p></div>
{field("cvMargin","Margin %","30")}
<div><label>Same as markup of</label><p id="cvMarkupOut" style="font-weight:700;font-size:1.15rem;margin:8px 0"></p></div>
</div></div>
<h2>Markup to margin chart</h2>
<table class="data"><tr><th>Markup on cost</th><th>Margin on price</th><th>Price on a $1,000 cost</th></tr>{rows}</table>
<h2>The formulas</h2>
<ul><li>Markup = (price − cost) ÷ cost</li><li>Margin = (price − cost) ÷ price</li><li>Margin = markup ÷ (1 + markup)</li><li>Markup = margin ÷ (1 − margin)</li><li>Price for a target margin = cost ÷ (1 − margin)</li></ul>
<h2>Why it matters on a bid</h2>
<p class="example">Job cost: $10,000. You want to keep 30% of the price. If you add a 30% <em>markup</em>, the price is $13,000 and your margin is only 23.1%, so you keep $3,000. Pricing for a 30% <em>margin</em> gives $14,285.71, and you keep $4,285.71. That's <strong>$1,285.71 more</strong> on one job.</p>
<h2>What about "10 and 10"?</h2>
<p>Many contractors add 10% overhead and 10% profit. Because the second 10% is added on top of the first, the total is $1.10 × 1.10 = <strong>21% markup</strong>, which is a <strong>17.4% margin</strong>. If your overhead is really 15% of sales, "10 and 10" may not cover it. Work out your real overhead first.</p>
<p>Price a full job from materials, labor hours and overhead with the free <a href="job-price-margin-calculator.html">Job Price &amp; Margin Calculator</a>.</p>
<div class="card cta"><strong>See your real margins, job by job.</strong> Track every bid, win rate and who still owes you.<br>{btn(L("job-bid-tracker"),"Job &amp; Bid Tracker")}{btn(L("contractor-starter-bundle"),"Contractor Starter Bundle",True)}{soon('<br>Want the full pricing method? '+btn(L("price-jobs-to-profit"),"Price Jobs to Profit guide",True))}</div>
{BACK}'''
faqs=[("What is the difference between markup and margin for contractors?","Markup is profit divided by the job cost. Margin is profit divided by the selling price. On a job that costs $1,000 and sells for $1,500, the markup is 50% and the margin is 33.3%."),
("Is a 20% markup the same as a 20% margin?","No. A 20% markup is a 16.7% margin. To get a 20% margin you need a 25% markup."),
("How do I convert markup to margin?","Margin = markup ÷ (1 + markup). For a 25% markup: 0.25 ÷ 1.25 = 20% margin."),
("What markup do I need for a 30% margin?","A 42.9% markup. Or divide your cost by 0.70 to get the price directly."),
("What is 10 and 10 in construction?","10% overhead plus 10% profit, applied one after the other. Together that's a 21% markup, or about a 17.4% margin.")]
js=r"""var $=function(i){return document.getElementById(i)};var pct=function(n){return isFinite(n)?n.toFixed(2)+'%':'—'};
function run(){$('cvMarginOut').textContent=pct(SOT.marginFromMarkup($('cvMarkup').value))+' margin';$('cvMarkupOut').textContent=pct(SOT.markupFromMargin($('cvMargin').value))+' markup';}
document.querySelectorAll('input').forEach(function(e){e.addEventListener('input',run)});run();"""
NEW_GUIDES.append((out,"Markup vs Margin for Contractors: Chart & Converter | Simple Owner Tools",desc,h1,body,faqs,js))

# ---------- 4. Security deposit itemized deductions ----------
out="security-deposit-itemized-deductions.html"
h1="Security Deposit Itemized Deductions: List, Letter and Calculator"
desc="How to write an itemized list of security deposit deductions: what you can and can't deduct, state deadlines, a sample return letter, and a free deposit deduction calculator."
items=[("d1","Unpaid rent","0"),("d2","Cleaning beyond normal","125"),("d3","Repairs: damage beyond normal wear and tear","240"),("d4","Replace lost keys / remotes","80"),("d5","Other","0")]
body=f'''{TAG}
<div class="card answer"><strong>Quick answer:</strong> list each deduction on its own line: what it was for, where in the unit, and the cost, with receipts or estimates. Subtract the total from the deposit and send the itemized list with any balance to the tenant's forwarding address <strong>before your state's deadline</strong> (often 14 to 30 days). You can't deduct for <strong>normal wear and tear</strong>.</div>
<div class="card"><h2 style="margin-top:0">Deposit deduction calculator</h2><div class="grid">
{field("deposit","Security deposit held $","1500")}
{"".join(field(i,l+" $",v) for i,l,v in items)}
</div></div>
<div class="card results" aria-live="polite"><table id="out"></table></div>
<h2>What to put on the itemized list</h2>
<ul><li>Tenant name, rental address and move-out date</li><li>Deposit amount held (and interest, if your state requires it)</li><li>One line per deduction: the item, the room, what was wrong, and the cost</li><li>Receipts, invoices or written estimates for each repair</li><li>Total deductions, and the amount returned or still owed</li><li>Date sent and how it was sent</li></ul>
<h2>Usually OK to deduct vs. normal wear and tear</h2>
<table class="data"><tr><th>Usually deductible (damage)</th><th>Usually not deductible (wear and tear)</th></tr>
<tr><td>Holes in walls, broken doors or blinds</td><td>Small nail holes, faded paint</td></tr>
<tr><td>Pet stains or burns in carpet</td><td>Carpet worn in walkways after years of use</td></tr>
<tr><td>Unpaid rent or utilities owed under the lease</td><td>Minor scuffs, loose grout from age</td></tr>
<tr><td>Trash or belongings left behind, heavy cleaning</td><td>Normal dust after a reasonable clean</td></tr></table>
<h2>Deadlines in a few states</h2>
<table class="data"><tr><th>State</th><th>Deadline to return deposit or send the itemized list</th></tr>
<tr><td>Arizona</td><td>14 business days (after move-out and the tenant's request)</td></tr>
<tr><td>California</td><td>21 days</td></tr><tr><td>New York</td><td>14 days</td></tr>
<tr><td>Illinois</td><td>30 days for the itemized damage statement (45 days to return the deposit if there's none)</td></tr>
<tr><td>Texas</td><td>30 days (tenant must give a forwarding address in writing)</td></tr></table>
<p class="sources">Sources: A.R.S. § 33-1321; Cal. Civ. Code § 1950.5; N.Y. Gen. Oblig. Law § 7-108; 765 ILCS 710/1; Tex. Prop. Code § 92.103. Missing a deadline can cost you the right to keep any of the deposit, and some states add penalties. Check your current state and local law.</p>
<h2>Sample security deposit return letter</h2>
<div class="card"><p>[Date]</p><p>[Tenant name]<br>[Forwarding address]</p><p>Re: Security deposit for [rental address], move-out [date]</p><p>Your security deposit was $[amount]. Below is an itemized list of deductions:</p><p>1. [Item, room, what was wrong]: $[cost] (receipt attached)<br>2. [Item, room, what was wrong]: $[cost] (estimate attached)</p><p>Total deductions: $[total]<br>Amount returned: $[amount], enclosed as [check number / payment method].</p><p>If you have questions about any item, contact me at [phone / email].</p><p>[Your name]</p></div>
<p>This is a general example, not legal advice. Some states require specific wording, interest, or a separate notice. Check yours.</p>
<div class="card cta"><strong>Win the deposit argument with a signed record.</strong> The Rental Inspection Kit has room-by-room move-in and move-out pages, a photo log, and a repair summary that adds itself up.<br>{btn(L("rental-inspection-kit"),"Rental Inspection Kit")}{btn(L("landlord-starter-bundle"),"Landlord Starter Bundle",True)}<br>Track deposits held for every unit in {f'<a href="{L("landlord-rent-tracker-pro")}">Rent Tracker Pro</a>'}.</div>
<p>See how to do the walkthrough in <a href="move-in-move-out-inspection.html">How to do a move-in / move-out inspection that protects the deposit</a>.</p>
{BACK}'''
faqs=[("What should an itemized list of security deposit deductions include?","Each deduction on its own line with the item, the room, what was wrong and the cost, plus receipts or estimates, the total deducted, and the amount returned. Include the tenant's name, the address and the move-out date."),
("How long does a landlord have to return a security deposit?","It depends on the state, usually 14 to 30 days after move-out. For example, 14 days in New York, 21 days in California and 30 days in Texas."),
("Can a landlord deduct for normal wear and tear?","No. Normal wear and tear, like small nail holes, faded paint or carpet worn from regular use, generally can't be charged to the tenant's deposit."),
("Do I need receipts for security deposit deductions?","Many states require receipts or estimates, and some require copies to be sent with the itemized list. Keeping them is the best way to back up each deduction."),
("What if the deductions are more than the deposit?","Send the itemized list showing the deposit used in full and the amount the tenant still owes. You can ask the tenant to pay the balance, or pursue it in small claims court.")]
js=MONEY_JS+r"""var ids=['d1','d2','d3','d4','d5'];function run(){var r=SOT.depositReturn($('deposit').value,ids.map(function(i){return $(i).value}));
$('out').innerHTML='<tr><td>Total deductions</td><td>'+money(r.deductions)+'</td></tr><tr class="big"><td>Return to tenant</td><td>'+money(r.refund)+'</td></tr>'+(r.tenantOwes>0?'<tr class="big"><td>Tenant still owes</td><td class="neg">'+money(r.tenantOwes)+'</td></tr>':'');}
document.querySelectorAll('input').forEach(function(e){e.addEventListener('input',run)});run();"""
NEW_GUIDES.append((out,"Security Deposit Itemized Deductions + Sample Letter | Simple Owner Tools",desc,h1,body,faqs,js))

for out,title,desc,h1,body,faqs,js in NEW_GUIDES:
    page(out,title,desc,h1,body,faqs,js,article(out,h1,desc))
