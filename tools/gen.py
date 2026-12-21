import json, html, os
BASE = "https://work-all-companies.github.io/simple-owner-tools/"
STORE = "https://simpleownertools.gumroad.com"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
import re
CFG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "site_config.json")))
def soon(h):
    """Links to products going live Dec 1; only rendered once dec1_products_live is true."""
    return h if CFG.get("dec1_products_live") else ""
def launch_filter(doc):
    """LAUNCH25 promo: add the code to product links and a banner line to product boxes.
    Turn off with tools/remove_launch.sh (sets launch_active=false in site_config.json)."""
    if not CFG.get("launch_active"):
        return doc
    code = CFG["launch_code"]
    doc = re.sub(r'(https://simpleownertools\.gumroad\.com/l/[a-z0-9-]+)(?=["\'])', r'\1?code=' + code, doc)
    banner = (f'<p class="launch"><strong>Launch week:</strong> 25% off with code {code}, '
              f'through {CFG["launch_end_label"]}</p>')
    doc = doc.replace('<div class="card cta">', '<div class="card cta">' + banner)
    expiry = ("<script>(function(){if(Date.now()<Date.parse('" + CFG["launch_expires_utc"] + "'))return;"
              "document.querySelectorAll('.launch').forEach(function(e){e.remove()});"
              "document.querySelectorAll('a[href*=\"?code=" + code + "\"]').forEach(function(a){a.href=a.href.replace('?code=" + code + "','')});})();</script>")
    return doc.replace('</body>', expiry + '\n</body>')

# Adds the pin campaign (utm_campaign) to Gumroad click event names, e.g. gumroad-lawn-care-forms-pack@hookA.
CAMP_JS = '''<script>(function(){var c="";try{c=new URLSearchParams(location.search).get("utm_campaign")||"";if(c){sessionStorage.setItem("sot_c",c)}else{c=sessionStorage.getItem("sot_c")||""}}catch(e){}if(!c)return;c=c.replace(/[^a-z0-9_-]/gi,"").slice(0,40);var f=function(e){var a=e.target&&e.target.closest&&e.target.closest("a[data-goatcounter-click]");if(!a)return;var b=a.getAttribute("data-goatcounter-click").split("@")[0];a.dataset.goatcounterClick=b+"@"+c};document.addEventListener("click",f,true);document.addEventListener("auxclick",f,true)})();</script>'''

def add_goat_clicks(doc):
    """Name outbound Gumroad clicks so GoatCounter can count them per product."""
    def repl(m):
        tag = m.group(0)
        if "data-goatcounter-click=" in tag:
            return tag
        path = m.group(1).split("?", 1)[0].rstrip("/")
        slug = re.search(r"/l/([a-z0-9-]+)$", path)
        name = f"gumroad-{slug.group(1)}" if slug else "gumroad-store"
        return tag[:-1] + f' data-goatcounter-click="{name}">'
    return re.sub(
        r'<a\s[^>]*href="(https://simpleownertools\.gumroad\.com[^"]*)"[^>]*>',
        repl,
        doc,
    )

def page(fname, title, desc, h1, body, faqs=None, script="", extra_ld=None):
    ld = ('<script type="application/ld+json">' + json.dumps(extra_ld, ensure_ascii=False) + '</script>') if extra_ld else ""
    if faqs:
        data = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
            {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
        ld += '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'
        faq_html = '<h2>Frequently asked questions</h2>' + "".join(
            f'<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>' for q,a in faqs)
        body = body + faq_html
    url = BASE + ("" if fname=="index.html" else fname)
    js = '<script src="calc.js"></script><script>' + script + '</script>' if script else ""
    # Homepage only. privacy.html is hand-written and is not passed through page().
    privacy_link = ' &middot; <a href="privacy.html">Privacy Policy</a>' if fname == "index.html" else ""
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="ADKojG0zzU8iyVpjYUh08ErdIvrX4rqqVGQHI9K0hCM" />
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<link rel="stylesheet" href="style.css">
<script data-goatcounter="https://simpleownertools.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
{CAMP_JS}
{ld}
</head>
<body>
<header class="site"><a href="./">Simple Owner Tools</a>
<nav><a href="job-price-margin-calculator.html">Job Price</a><a href="rental-cash-flow-calculator.html">Rental Cash Flow</a><a href="prorated-rent-calculator.html">Prorated Rent</a><a href="./#pricing">How Much to Charge</a><a href="./#guides">Guides</a><a href="{STORE}">Store</a></nav></header>
<main>
<h1>{html.escape(h1)}</h1>
{body}
</main>
<footer>
<p>These free calculators give estimates only. They are not financial, tax, or legal advice. Check local laws and your lease, and talk to a qualified professional before making decisions.</p>
<p>No ads, no cookies. A privacy-friendly counter records page views and store-link clicks; numbers you type stay in your browser. &middot; <a href="{STORE}">Simple Owner Tools store</a>{privacy_link}</p>
</footer>
{js}
</body>
</html>
'''
    open(os.path.join(OUT,fname),"w").write(add_goat_clicks(launch_filter(doc)))

def field(id, label, value="", hint="", step="any"):
    h = f' <small>{hint}</small>' if hint else ''
    return f'<div><label for="{id}">{label}{h}</label><input id="{id}" type="number" inputmode="decimal" step="{step}" value="{value}"></div>'

# ---------- Job price ----------
job_body = f'''
<p>Type in your costs and the profit margin you want. The calculator gives you the price to charge, your profit in dollars, and the markup that matches your margin.</p>
<div class="card"><form id="f" onsubmit="return false"><div class="grid">
{field("materials","Materials $","1200")}
{field("hours","Labor hours","10")}
{field("rate","Labor rate $ per hour","50", "(what labor costs you)")}
{field("other","Other job costs $","0","(permits, dump fees, subs)")}
{field("overheadPct","Overhead %","10","(added on top of costs)")}
{field("marginPct","Target margin %","30","(profit as % of price)")}
</div></form></div>
<div class="card results" aria-live="polite"><table id="out"></table></div>
<div class="card"><h2 style="margin-top:0">Markup ↔ margin converter</h2><div class="grid">
{field("cvMarkup","Markup %","50")}
<div><label>Same as margin of</label><p id="cvMarginOut" style="font-weight:700;font-size:1.15rem;margin:8px 0"></p></div>
{field("cvMargin","Margin %","25")}
<div><label>Same as markup of</label><p id="cvMarkupOut" style="font-weight:700;font-size:1.15rem;margin:8px 0"></p></div>
</div></div>
<div class="card cta"><strong>Track every bid and job in one sheet.</strong> The Job &amp; Bid Tracker logs bids, wins, losses and who still owes you.<br>
<a class="btn" href="{STORE}/l/job-bid-tracker">Job &amp; Bid Tracker</a><a class="btn alt" href="{STORE}/l/contractor-starter-bundle">Contractor Starter Bundle</a></div>
<h2>How to use it</h2>
<ol><li>Add up materials for the job.</li><li>Enter labor hours and what an hour of labor costs you (wages plus payroll costs).</li><li>Add other job costs and your overhead percent (insurance, truck, phone, office).</li><li>Enter the margin you want to keep. The price updates as you type.</li></ol>
<h2>Example</h2>
<p class="example">Materials $1,200, 10 hours at $50 ($500), overhead 10%. Total cost = $1,700 + $170 = <strong>$1,870</strong>. For a 30% margin, price = $1,870 ÷ (1 − 0.30) = <strong>$2,671.43</strong>. Profit = $801.43, which is a 42.86% markup on cost.</p>
<h2>Markup vs margin</h2>
<p>Markup is profit divided by <em>cost</em>. Margin is profit divided by <em>price</em>. A 30% markup only gives you a 23.1% margin, so pricing with markup when you meant margin leaves money on the table.</p>
'''
job_faq = [
 ("What is the difference between markup and margin?","Markup is profit as a percent of your cost. Margin is profit as a percent of the selling price. On a job that costs $1,000 and sells for $1,500, markup is 50% and margin is 33.3%."),
 ("How do I price a job for a 30% margin?","Divide your total cost by 0.70. For a 25% margin divide by 0.75, for 40% divide by 0.60. This calculator does it for you."),
 ("What should I include in overhead?","Costs that are not tied to one job: insurance, vehicle, fuel, phone, software, office, licenses and your own admin time. Many small contractors use 10% to 20%."),
 ("What margin should a contractor charge?","It depends on trade and market, but many small contractors aim for 20% to 40% gross margin after materials, labor and overhead."),
 ("How do I convert markup to margin?","Margin = markup ÷ (1 + markup). A 50% markup is a 33.3% margin. Going the other way, markup = margin ÷ (1 − margin).")]
job_js = r'''
var $=function(i){return document.getElementById(i)};
var money=function(n){return (n<0?'-':'')+'$'+Math.abs(n).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2})};
var pct=function(n){return isFinite(n)?n.toFixed(2)+'%':'—'};
function run(){
 var r=SOT.jobPrice({materials:$('materials').value,hours:$('hours').value,rate:$('rate').value,other:$('other').value,overheadPct:$('overheadPct').value,marginPct:$('marginPct').value});
 if(r.error){$('out').innerHTML='<tr><td class="err">'+r.error+'</td></tr>';return;}
 $('out').innerHTML='<tr><td>Labor cost</td><td>'+money(r.labor)+'</td></tr><tr><td>Overhead</td><td>'+money(r.overhead)+'</td></tr><tr><td>Total job cost</td><td>'+money(r.cost)+'</td></tr><tr class="big"><td>Price to charge</td><td>'+money(r.price)+'</td></tr><tr class="big"><td>Profit</td><td>'+money(r.profit)+'</td></tr><tr><td>Margin (profit ÷ price)</td><td>'+pct(r.marginPct)+'</td></tr><tr><td>Markup (profit ÷ cost)</td><td>'+pct(r.markupPct)+'</td></tr>';
 $('cvMarginOut').textContent=pct(SOT.marginFromMarkup($('cvMarkup').value))+' margin';
 $('cvMarkupOut').textContent=pct(SOT.markupFromMargin($('cvMargin').value))+' markup';
}
document.querySelectorAll('input').forEach(function(e){e.addEventListener('input',run)});run();
'''
page("job-price-margin-calculator.html","Contractor Job Price & Margin Calculator (Free) | Simple Owner Tools",
 "Free contractor pricing calculator: enter materials, labor and overhead, pick a target margin, and get the price, profit and markup. Includes a markup to margin converter.",
 "Contractor Job Price & Margin Calculator", job_body, job_faq, job_js)

# ---------- Rental cash flow ----------
rent_body = f'''
<p>See what a rental really puts in your pocket each month and year after vacancy, expenses and the mortgage. You also get cap rate and cash-on-cash return.</p>
<div class="card"><form onsubmit="return false">
<h2 style="margin-top:0">Income</h2><div class="grid">
{field("rent","Monthly rent $","1800")}
{field("otherIncome","Other monthly income $","0","(laundry, pet fees)")}
{field("vacancyPct","Vacancy %","5","(rent you expect to miss)")}
</div>
<h2>Monthly expenses</h2><div class="grid">
{field("tax","Property tax $ per month","200")}
{field("insurance","Insurance $ per month","100")}
{field("repairs","Repairs &amp; upkeep $ per month","90")}
{field("mgmtPct","Management %","8","(of rent collected; 0 if self-managed)")}
{field("utilities","Utilities you pay $","0")}
{field("hoa","HOA $","0")}
{field("otherExp","Other expenses $","0")}
</div>
<h2>Mortgage</h2>
<p style="margin-top:0">Enter your monthly payment (principal + interest), <em>or</em> leave it blank and fill in the loan.</p><div class="grid">
{field("payment","Monthly mortgage payment $","","(leave blank to figure it)")}
{field("loan","Loan amount $","160000")}
{field("ratePct","Interest rate %","6")}
{field("years","Loan term (years)","30")}
</div>
<h2>Purchase</h2><div class="grid">
{field("price","Purchase price $","200000","(for cap rate)")}
{field("cashInvested","Cash you put in $","45000","(down payment + closing + rehab)")}
</div></form></div>
<div class="card results" aria-live="polite"><table id="out"></table></div>
<div class="card cta"><strong>Track rent, late fees and expenses for every unit.</strong><br>
<a class="btn" href="{STORE}/l/landlord-rent-tracker">Landlord Rent Tracker</a><a class="btn alt" href="{STORE}/l/landlord-rent-tracker-pro">Rent Tracker Pro (cash flow by property)</a></div>
<h2>How to use it</h2>
<ol><li>Enter the monthly rent and how much vacancy to plan for (5% to 8% is common).</li><li>Enter monthly expenses. Divide yearly bills like taxes and insurance by 12.</li><li>Enter your mortgage payment, or the loan amount, rate and term.</li><li>Add the purchase price and the cash you put in to see cap rate and cash-on-cash return.</li></ol>
<h2>Example</h2>
<p class="example">Rent $1,800, 5% vacancy ($90), so $1,710 collected. Expenses: tax $200, insurance $100, repairs $90, management 8% of $1,710 ($136.80) = $526.80. Net operating income = <strong>$1,183.20</strong> a month. A $160,000 loan at 6% for 30 years is $959.28 a month, so cash flow is <strong>$223.92 a month ($2,687.03 a year)</strong>. Cap rate = $14,198.40 ÷ $200,000 = 7.10%. Cash-on-cash = $2,687.03 ÷ $45,000 = 5.97%.</p>
'''
rent_faq = [
 ("How do you calculate rental property cash flow?","Start with rent, subtract vacancy, subtract operating expenses (taxes, insurance, repairs, management, utilities, HOA) to get net operating income, then subtract the mortgage payment. What is left is cash flow."),
 ("What is cap rate?","Cap rate is yearly net operating income divided by the purchase price. It ignores the loan, so it lets you compare properties no matter how they are financed."),
 ("What is cash-on-cash return?","Cash-on-cash return is yearly cash flow after the mortgage divided by the cash you actually put in: down payment, closing costs and upfront repairs."),
 ("What vacancy rate should I use?","Many landlords use 5% to 8%, which is roughly two to four weeks empty per year. Use your local numbers if you know them."),
 ("Does cash flow include principal paydown or appreciation?","No. This calculator shows cash in your pocket. Principal paydown, appreciation and tax effects are extra and are not counted here.")]
rent_js = r'''
var $=function(i){return document.getElementById(i)};
var money=function(n){return (n<0?'-':'')+'$'+Math.abs(n).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2})};
var pct=function(n){return n===null?'—':n.toFixed(2)+'%'};
var ids=['rent','otherIncome','vacancyPct','tax','insurance','repairs','mgmtPct','utilities','hoa','otherExp','payment','loan','ratePct','years','price','cashInvested'];
function run(){var o={};ids.forEach(function(i){o[i]=$(i).value});var r=SOT.rentalCashFlow(o);
 var c=function(n){return '<span class="'+(n<0?'neg':'')+'">'+money(n)+'</span>'};
 $('out').innerHTML='<tr><td>Rent collected (after vacancy)</td><td>'+money(r.collected)+'</td></tr><tr><td>Operating expenses</td><td>'+money(r.expenses)+'</td></tr><tr><td>Net operating income</td><td>'+money(r.noi)+' / mo</td></tr><tr><td>Mortgage payment</td><td>'+money(r.payment)+'</td></tr><tr class="big"><td>Monthly cash flow</td><td>'+c(r.cashFlow)+'</td></tr><tr class="big"><td>Yearly cash flow</td><td>'+c(r.cashFlowYear)+'</td></tr><tr><td>Cap rate</td><td>'+pct(r.capRatePct)+'</td></tr><tr><td>Cash-on-cash return</td><td>'+pct(r.cashOnCashPct)+'</td></tr>';}
document.querySelectorAll('input').forEach(function(e){e.addEventListener('input',run)});run();
'''
page("rental-cash-flow-calculator.html","Rental Property Cash Flow Calculator (Free) | Simple Owner Tools",
 "Free rental property cash flow calculator. Enter rent, vacancy, expenses and mortgage to see monthly and yearly cash flow, cap rate and cash-on-cash return.",
 "Rental Property Cash Flow Calculator", rent_body, rent_faq, rent_js)

# ---------- Prorated rent ----------
pro_body = f'''
<p>Figure out partial-month rent when a tenant moves in or out mid-month. You see the answer three common ways so you can use the one your lease or local rules call for.</p>
<div class="card"><form onsubmit="return false"><div class="grid">
{field("rent","Monthly rent $","1200")}
<div><label for="date">Move-in or move-out date</label><input id="date" type="date" value="2026-09-20"></div>
<div><label for="mode">This date is the</label><select id="mode"><option value="in">Move-in day (charge from this day to month end)</option><option value="out">Move-out day (charge from the 1st through this day)</option></select></div>
</div></form></div>
<div class="card results" aria-live="polite"><table id="out"></table></div>
<div class="card cta"><strong>Keep every rent payment, partial month and late fee in one place.</strong><br>
<a class="btn" href="{STORE}/l/landlord-rent-tracker">Landlord Rent Tracker</a><a class="btn alt" href="{STORE}/l/landlord-starter-bundle">Landlord Starter Bundle</a></div>
<h2>How to use it</h2>
<ol><li>Enter the full monthly rent.</li><li>Pick the move-in or move-out date.</li><li>Choose whether it is a move-in (tenant pays from that day to the end of the month) or a move-out (tenant pays from the 1st through that day). Both the move-in and move-out days are counted as days the tenant pays for.</li></ol>
<h2>The three methods</h2>
<ul><li><strong>Days in the month:</strong> rent ÷ days in that month × days charged. Most common.</li><li><strong>365-day year:</strong> rent × 12 ÷ 365 × days charged. Same daily rate every month.</li><li><strong>360-day (banker's) year:</strong> rent ÷ 30 × days charged. Treats every month as 30 days.</li></ul>
<h2>Example</h2>
<p class="example">Rent $1,200, move-in September 20. September has 30 days, so the tenant pays for 11 days (Sept 20–30). Days-in-month: $1,200 ÷ 30 × 11 = <strong>$440.00</strong>. 365-day: $1,200 × 12 ÷ 365 × 11 = <strong>$433.97</strong>. 360-day: $1,200 ÷ 30 × 11 = <strong>$440.00</strong>.</p>
'''
pro_faq = [
 ("How do I calculate prorated rent?","Find the daily rent, then multiply by the number of days the tenant lives there that month. The most common daily rent is monthly rent divided by the number of days in that month."),
 ("Is the move-in day counted?","Usually yes. The tenant pays for the day they get the keys. This calculator counts both the move-in day and the move-out day as paid days."),
 ("Which proration method should a landlord use?","Use the method your lease names. If it does not say, the days-in-the-month method is the most common. Some states or cities set rules, so check local law."),
 ("Why does the 365-day method give a different answer?","It uses the same daily rate all year (rent × 12 ÷ 365), so short months like February cost a bit less and 31-day months cost a bit more than the days-in-the-month method."),
 ("What about February in a leap year?","The calculator knows leap years. February 2028 has 29 days, so the daily rent with the days-in-month method is rent ÷ 29.")]
pro_js = r'''
var $=function(i){return document.getElementById(i)};
var money=function(n){return '$'+n.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2})};
function run(){var r=SOT.proratedRent($('rent').value,$('date').value,$('mode').value);
 if(r.error){$('out').innerHTML='<tr><td class="err">'+r.error+'</td></tr>';return;}
 $('out').innerHTML='<tr><td>Days in that month</td><td>'+r.daysInMonth+'</td></tr><tr><td>Days charged</td><td>'+r.days+'</td></tr><tr class="big"><td>Days-in-month method</td><td>'+money(r.actual)+'</td></tr><tr><td>365-day year method</td><td>'+money(r.y365)+'</td></tr><tr><td>360-day (banker\'s) method</td><td>'+money(r.y360)+'</td></tr><tr><td>Daily rent (days-in-month)</td><td>'+money(SOT.round2(r.dailyActual))+'</td></tr>';}
['rent','date','mode'].forEach(function(i){$(i).addEventListener('input',run);$(i).addEventListener('change',run)});run();
'''
page("prorated-rent-calculator.html","Prorated Rent Calculator for Move-In & Move-Out (Free) | Simple Owner Tools",
 "Free prorated rent calculator for landlords and tenants. Enter monthly rent and a move-in or move-out date to get partial-month rent by days in month, 365-day or 360-day methods.",
 "Prorated Rent Calculator", pro_body, pro_faq, pro_js)


# ---------- Guides ----------
import markdown
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "guides-src")
def btn(href, text, alt=False): return f'<a class="btn{" alt" if alt else ""}" href="{href}">{text}</a>'
GUIDES = [
 ("01-track-rental-income-excel.md", "track-rental-income-excel.html",
  "How to Track Rental Income and Expenses in a Spreadsheet | Simple Owner Tools",
  "A simple way for small landlords to track rent, expenses and cash flow by property in Excel or Google Sheets, with a monthly habit that takes a few minutes.",
  '<strong>Free calculators:</strong> check a property with the <a href="rental-cash-flow-calculator.html">Rental Cash Flow Calculator</a>, or figure partial months with the <a href="prorated-rent-calculator.html">Prorated Rent Calculator</a>.',
  '<strong>Skip the setup.</strong> Get a rent tracker that already works.<br>' + btn(STORE+"/l/landlord-rent-tracker","Landlord Rent Tracker") + btn(STORE+"/l/landlord-rent-tracker-pro","Rent Tracker Pro",True) + btn(STORE+"/l/landlord-starter-bundle","Landlord Starter Bundle",True)),
 ("02-contractor-bid-tracker.md", "contractor-bid-tracker.html",
  "How to Track Bids, Wins and Unpaid Invoices (Contractors) | Simple Owner Tools",
  "How small contractors can track every bid, their real win rate, open bids and money still owed in one simple spreadsheet, with a weekly 10-minute habit.",
  '<strong>Free calculator:</strong> price your next bid for the margin you want with the <a href="job-price-margin-calculator.html">Contractor Job Price &amp; Margin Calculator</a>.',
  '<strong>Skip the setup.</strong> Get a bid tracker that already works.<br>' + btn(STORE+"/l/job-bid-tracker","Job &amp; Bid Tracker") + btn(STORE+"/l/contractor-starter-bundle","Contractor Starter Bundle",True)),
 ("03-move-in-move-out-inspection.md", "move-in-move-out-inspection.html",
  "Move-In / Move-Out Inspection Checklist Guide for Landlords | Simple Owner Tools",
  "How to do a move-in and move-out rental inspection that protects the security deposit: what to write down, how to take photos, and how to total repairs.",
  '<strong>Free calculator:</strong> tenant moving mid-month? Use the <a href="prorated-rent-calculator.html">Prorated Rent Calculator</a>.',
  '<strong>Get the forms.</strong> Room-by-room pages, photo log and a repair summary that adds itself up.<br>' + btn(STORE+"/l/rental-inspection-kit","Rental Inspection Kit") + btn(STORE+"/l/landlord-starter-bundle","Landlord Starter Bundle",True)),
 ("04-contractor-estimate-invoice-forms.md", "contractor-estimate-invoice-forms.html",
  "Contractor Estimate, Change Order & Invoice Forms Guide | Simple Owner Tools",
  "The six forms a one-truck contractor needs, in job order: estimate, change order, work order, punch list, invoice and receipt, and how to keep the numbers consistent.",
  '<strong>Free calculator:</strong> get the price for your estimate with the <a href="job-price-margin-calculator.html">Contractor Job Price &amp; Margin Calculator</a>.',
  '<strong>Get the forms.</strong> All six as fillable PDFs with totals that add themselves up.<br>' + btn(STORE+"/l/contractor-paperwork-pack","Contractor Paperwork Pack") + btn(STORE+"/l/contractor-starter-bundle","Contractor Starter Bundle",True) + '<br>Run a lawn care business? See the ' + f'<a href="{STORE}/l/lawn-care-forms-pack">Lawn Care Business Forms Pack</a>.' + soon(f'<br>Auto repair shop? See the <a href="{STORE}/l/auto-repair-forms-pack">Auto Repair Shop Forms Pack</a>. Cleaning business? See the <a href="{STORE}/l/cleaning-business-forms-pack">Cleaning Business Forms Pack</a>.')),
]
for src, out, title, desc, calc_box, cta in GUIDES:
    md = open(os.path.join(SRC, src)).read()
    lines = md.splitlines(); h1 = lines[0].lstrip("# ").strip(); rest = "\n".join(lines[1:])
    body_html = markdown.markdown(rest, extensions=["sane_lists"])
    # put the free-calculator box after the first section of text
    parts = body_html.split("<h2>", 1)
    body_html = parts[0] + f'<div class="card">{calc_box}</div>' + ("<h2>" + parts[1] if len(parts) > 1 else "")
    body = f'<p style="color:#5b6775;margin-top:0">Guide &middot; Simple Owner Tools</p>{body_html}<div class="card cta">{cta}</div><p><a href="./">&larr; All free calculators and guides</a></p>'
    art = {"@context":"https://schema.org","@type":"Article","headline":h1,"description":desc,
           "url":BASE+out,"datePublished":"2026-11-30","dateModified":"2026-11-30",
           "author":{"@type":"Organization","name":"Simple Owner Tools"},
           "publisher":{"@type":"Organization","name":"Simple Owner Tools"}}
    page(out, title, desc, h1, body, None, "", art)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'guides2.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'calcpages.py')).read())
LASTMOD = {"monthly-budget-calculator.html": "2026-12-07", "": "2026-12-21", "privacy.html": "2026-12-21"}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'partypages.py')).read())

# ---------- Index ----------
idx_body = f'''
<p>Free, simple calculators for landlords, contractors and small business owners. No sign-up, no ads. Just type your numbers.</p>
<ul class="tools">
<li class="card"><h2 style="margin-top:0"><a href="job-price-margin-calculator.html">Contractor Job Price &amp; Margin Calculator</a></h2>Turn materials, labor and overhead into a price that hits your target margin. Includes a markup ↔ margin converter.</li>
<li class="card"><h2 style="margin-top:0"><a href="rental-cash-flow-calculator.html">Rental Property Cash Flow Calculator</a></h2>Monthly and yearly cash flow after vacancy, expenses and mortgage, plus cap rate and cash-on-cash return.</li>
<li class="card"><h2 style="margin-top:0"><a href="prorated-rent-calculator.html">Prorated Rent Calculator</a></h2>Partial-month rent for a move-in or move-out, shown by days-in-month, 365-day and 360-day methods.</li>
</ul>
<h2 id="pricing">How Much to Charge: Pricing Calculators</h2>
<ul class="tools">
''' + "".join(f'<li class="card"><h3 style="margin-top:0"><a href="{c[0]}">{html.escape(c[3])}</a></h3>{html.escape(c[4])}</li>\n' for c in CALC_PAGES) + f'''</ul>
<h2 id="party">Holiday Party Games</h2>
<ul class="tools">
''' + "".join(f'<li class="card"><h3 style="margin-top:0"><a href="{c[0]}">{html.escape(c[3])}</a></h3>{html.escape(c[4])}</li>\n' for c in PARTY_PAGES) + f'''</ul>
<h2 id="guides">Guides</h2>
<ul class="tools">
<li class="card"><h3 style="margin-top:0"><a href="track-rental-income-excel.html">How to track rental income and expenses in a simple spreadsheet</a></h3>A few minutes a month: rent received, expenses and cash flow by property.</li>
<li class="card"><h3 style="margin-top:0"><a href="contractor-bid-tracker.html">How to track bids, wins and unpaid invoices as a small contractor</a></h3>One row per bid, a real win rate, and a one-minute list of who still owes you.</li>
<li class="card"><h3 style="margin-top:0"><a href="move-in-move-out-inspection.html">How to do a move-in / move-out inspection that protects the deposit</a></h3>Walk the unit twice on the same form, take photos, and add up repairs on one page.</li>
<li class="card"><h3 style="margin-top:0"><a href="how-to-calculate-late-fees-on-rent.html">How to calculate late fees on rent</a></h3>Flat, percent or daily fees after a grace period, with common state caps and a free calculator.</li>
<li class="card"><h3 style="margin-top:0"><a href="security-deposit-itemized-deductions.html">Security deposit itemized deductions</a></h3>What you can deduct, state deadlines, a sample return letter and a deposit calculator.</li>
<li class="card"><h3 style="margin-top:0"><a href="markup-vs-margin-for-contractors.html">Markup vs margin for contractors</a></h3>A 50% markup is only a 33% margin. Chart, converter and the "10 and 10" math.</li>
<li class="card"><h3 style="margin-top:0"><a href="lawn-mowing-price-per-acre.html">How much to charge for lawn mowing per acre</a></h3>Typical 2026 per-acre rates and a calculator based on your own mowing time.</li>
<li class="card"><h3 style="margin-top:0"><a href="contractor-estimate-invoice-forms.html">Estimate, change order and invoice: the six forms a contractor needs</a></h3>The paperwork for a job, in order, with numbers that match from estimate to receipt.</li>
</ul>
<div class="card cta"><strong>Want to track it all?</strong> Simple Owner Tools makes plain, ready-to-use spreadsheets and forms: rent trackers, job &amp; bid trackers, inspection kits and paperwork packs.<br><a class="btn" href="{STORE}">Visit the Simple Owner Tools store</a></div>
'''
page("index.html","Free Calculators for Landlords & Contractors | Simple Owner Tools",
 "Free, simple calculators for small business owners: contractor job price and margin, rental property cash flow, and prorated rent. No sign-up, no ads.",
 "Free Calculators for Landlords & Contractors", idx_body)

pages = ["","job-price-margin-calculator.html","rental-cash-flow-calculator.html","prorated-rent-calculator.html"] + [g[1] for g in GUIDES] + [g[0] for g in NEW_GUIDES] + [c[0] for c in CALC_PAGES] + [c[0] for c in PARTY_PAGES] + ["privacy.html"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f'  <url><loc>{BASE}{p}</loc><lastmod>{LASTMOD.get(p, "2026-11-30")}</lastmod></url>\n' for p in pages) + '</urlset>\n'
open(os.path.join(OUT,"sitemap.xml"),"w").write(sm)
open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
open(os.path.join(OUT,".nojekyll"),"w").write("")
