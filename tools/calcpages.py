# "How much to charge for..." calculator pages (exec'd from gen.py, after guides2.py).
# Provides CALC_PAGES = [(filename, title, desc, h1, card_blurb)] for the index and sitemap.
# Only live Gumroad products are linked; Dec 1 products appear via best()/soon() once dec1_products_live is true.
CALC_PAGES = []
def best(live_html, fallback_html):
    """Use live_html once the Dec 1 products are live, otherwise the fallback (a product that is live now)."""
    return live_html if CFG.get("dec1_products_live") else fallback_html
def calc_page(out, title, desc, h1, blurb, body, faqs, js):
    page(out, title, desc, h1, body, faqs, MONEY_JS + js, article(out, h1, desc))
    CALC_PAGES.append((out, title, desc, h1, blurb))
def jobcalc_link(extra=""):
    return f'<p>Pricing a bigger job with materials and overhead? Use the free <a href="job-price-margin-calculator.html">Job Price &amp; Margin Calculator</a>.{extra}</p>'

# ---------- 1. Lawn mowing price calculator ----------
out = "lawn-mowing-price-calculator.html"
h1 = "Lawn Mowing Price Calculator: How Much to Charge per Lawn"
desc = "Free lawn mowing price calculator. Enter lawn size, mowing speed, trim and travel time and your hourly rate to get a price per visit and for the season."
body = f'''{TAG}
<div class="card answer"><strong>Quick answer:</strong> price a lawn from the time it takes you. <strong>(mowing time + trim, cleanup and travel time) &times; your hourly rate + fuel</strong>, then apply a minimum charge so tiny lawns still pay for the trip. The calculator below does the math as you type.</div>
<div class="card"><h2 style="margin-top:0">Lawn mowing price calculator</h2><div class="grid">
{field("sqft","Lawn size (sq ft)","10000","(mowable grass; 43,560 sq ft = 1 acre)")}
{field("sph","Mowing speed (sq ft per hour)","15000","(time yourself; wider decks are faster)")}
{field("trim","Trim and edge (minutes)","15")}
{field("cleanup","Blow and cleanup (minutes)","10")}
{field("travel","Travel to the lawn (minutes)","10")}
{field("rate","Your hourly rate $","60","(what you want to earn per hour)")}
{field("fuel","Fuel and supplies per visit $","3")}
{field("sur","Extra for slopes or obstacles %","0","(hills, fences, lots of trees)")}
{field("min","Minimum charge per visit $","40")}
{field("disc","Weekly customer discount %","10","(0 for none)")}
{field("visits","Mows per season","26","(for the season total)")}
</div></div>
<div class="card results" aria-live="polite"><table id="out"></table></div>
<p class="example">The starting numbers are an <strong>example</strong>, not a market price. Replace the mowing speed, hourly rate and minimum with your own.</p>
<div class="card cta"><strong>Quote it, log it, bill it.</strong> The Lawn Care Business Forms Pack has an estimate, visit log, invoice and receipt that add up the totals for you.<br>{btn(L("lawn-care-forms-pack"),"Lawn Care Forms Pack")}</div>
<h2>How to price a lawn mowing job</h2>
<ol><li><strong>Measure the lawn.</strong> Use a free satellite map or a measuring wheel to get the mowable square feet. Leave out the house, driveway and beds. One acre is 43,560 sq ft.</li>
<li><strong>Time your own mowing speed.</strong> Mow a measured patch with a stopwatch. Divide square feet by hours to get sq ft per hour. A wide deck on open grass is much faster than a push mower around trees.</li>
<li><strong>Add the work around the mowing.</strong> Trimming, edging, blowing off the drive and driving to the job all take paid time.</li>
<li><strong>Pick an hourly rate that covers your costs.</strong> It has to pay you and also cover equipment, insurance, repairs and slow days, not just your wages.</li>
<li><strong>Set a minimum.</strong> A small lawn can take less time than the drive. A minimum charge keeps every stop worth it.</li>
<li><strong>Decide on recurring pricing.</strong> Many crews give weekly customers a lower price because the route is planned and the grass is shorter. Enter that discount to see the season total.</li></ol>
<h2>Example</h2>
<p class="example">A 10,000 sq ft lawn at 15,000 sq ft per hour is 0.67 hours of mowing. Add 15 minutes of trimming, 10 of cleanup and 10 of travel (0.58 hours) for 1.25 hours on the job. At $60 an hour that is $75, plus $3 for fuel and supplies = <strong>$78.00 per visit</strong>. These figures are examples only.</p>
<h2>Per lawn, per acre or by the hour?</h2>
<p>Customers like a flat price per visit, so quote that. Work it out from your time, as above, then round to a clean number. For large open properties you can also check your price per acre: see <a href="lawn-mowing-price-per-acre.html">how much to charge for lawn mowing per acre</a>.</p>
{jobcalc_link()}
{BACK}'''
faqs = [("How much should I charge to mow a lawn?","There is no single right number. It depends on lawn size, how fast you mow, how much trimming there is, your travel time and your costs. Work out your time on the job, multiply by the hourly rate you need, add fuel, and compare it with what other local crews charge."),
("Should I charge by square foot, by the acre or by the hour?","Customers usually want one flat price per visit. Use time and your hourly rate to work out that price, then check it as a price per 1,000 sq ft or per acre to make sure it is consistent across your route."),
("How fast can I mow a lawn?","It depends on the mower, deck width, the shape of the lawn and the obstacles. The only reliable way is to time yourself on a measured patch, then enter your own sq ft per hour."),
("Should I have a minimum charge?","Yes. Small lawns can take less time than the drive, fuel and setup. A minimum charge guarantees each stop pays for itself."),
("Should I give weekly customers a discount?","Many mowing businesses do, because recurring customers give them steady work and a planned route. Choose a discount you can afford and enter it above to see the season total."),
("What should my hourly rate cover?","Your own pay plus the cost of running the business: equipment, fuel, repairs, insurance, marketing and the time you spend quoting and billing.")]
js = r'''function run(){var r=SOT.lawnPrice({sqft:$('sqft').value,sqftPerHour:$('sph').value,trimMin:$('trim').value,cleanupMin:$('cleanup').value,travelMin:$('travel').value,rate:$('rate').value,fuel:$('fuel').value,surchargePct:$('sur').value,minimum:$('min').value,discountPct:$('disc').value,visits:$('visits').value});
$('out').innerHTML='<tr><td>Mowing time</td><td>'+r.mowHours.toFixed(2)+' hours</td></tr><tr><td>Total time on the job</td><td>'+r.hours.toFixed(2)+' hours</td></tr><tr class="big"><td>Price per visit (one-time)</td><td>'+money(r.price)+'</td></tr><tr class="big"><td>Weekly customer price per visit</td><td>'+money(r.recurring)+'</td></tr><tr><td>Season total at the weekly price</td><td>'+money(r.season)+'</td></tr><tr><td>Price per 1,000 sq ft</td><td>'+money(r.per1000)+'</td></tr>'+(r.minApplied?'<tr><td colspan="2">Your minimum charge was used.</td></tr>':'');}
document.querySelectorAll('input').forEach(function(e){e.addEventListener('input',run)});run();'''
calc_page(out,"Lawn Mowing Price Calculator (Free) | Simple Owner Tools",desc,h1,"Price a lawn from its size, your mowing speed, trim and travel time and your hourly rate. Includes a minimum charge and season total.",body,faqs,js)

# ---------- 2. Snow removal price calculator ----------
out = "snow-removal-price-calculator.html"
h1 = "Snow Removal Price Calculator: How Much to Charge per Plow or Shovel"
desc = "Free snow removal pricing calculator. Work out a price per visit and a seasonal contract from area cleared, time, equipment and ice melt costs."
body = f'''{TAG}
<div class="card answer"><strong>Quick answer:</strong> price each visit from your time and costs: <strong>(clearing time + setup and travel) &times; your hourly rate, plus equipment, fuel and ice melt</strong>. Add an extra for deep snow and a minimum so a short driveway still pays. For a seasonal contract, multiply by the pushes you expect and offer a fair discount.</div>
<div class="card"><h2 style="margin-top:0">Snow removal price calculator</h2><div class="grid">
{field("area","Area to clear (sq ft)","1800","(driveway plus walks)")}
{field("sph","Clearing speed (sq ft per hour)","6000","(plow, blower or shovel; time yourself)")}
{field("setup","Setup and load-up (minutes)","10")}
{field("travel","Travel (minutes)","10")}
{field("rate","Your hourly rate $","75","(what you want to earn per hour)")}
{field("deep","Extra for deep or heavy snow %","0","(0 for a normal fall)")}
{field("equip","Equipment and fuel per visit $","10","(fuel, blade wear, machine costs)")}
{field("material","Ice melt cost per visit $","0","(your cost; 0 if not applied)")}
{field("markup","Markup on ice melt %","25")}
{field("min","Minimum charge per visit $","35")}
{field("cdisc","Seasonal contract discount %","10","(0 for none)")}
{field("pushes","Expected visits per season","12","(your best guess for a normal winter)")}
{field("months","Contract months","4","(to spread payments evenly)")}
</div></div>
<div class="card results" aria-live="polite"><table id="out"></table></div>
<p class="example">The starting numbers are an <strong>example</strong>, not a market price. Replace the clearing speed, hourly rate, minimum and expected visits with your own.</p>
<div class="card cta"><strong>Estimate, log and invoice every visit.</strong> The Lawn Care Business Forms Pack works for any outdoor property service: a quote, a visit log, an invoice and a receipt with totals that add themselves up.<br>{btn(L("lawn-care-forms-pack"),"Lawn Care Forms Pack")}{btn(L("job-bid-tracker"),"Job &amp; Bid Tracker",True)}</div>
<h2>How to price snow removal</h2>
<ol><li><strong>Measure what you clear.</strong> Multiply length by width for the driveway, then add walks, steps and any lot space. Enter total square feet.</li>
<li><strong>Time yourself.</strong> Clear a measured area with a stopwatch to get sq ft per hour. A truck plow, a walk-behind blower and a shovel are very different speeds.</li>
<li><strong>Count the time around the clearing.</strong> Loading the truck, driving to the property and finishing touches are all paid time.</li>
<li><strong>Add the costs of running equipment.</strong> Fuel, blade or skid-shoe wear and ice melt cost money every visit.</li>
<li><strong>Charge more for heavy storms.</strong> Deep, wet or drifted snow takes longer. Many contractors set a trigger depth and a surcharge in the agreement.</li>
<li><strong>Offer per-visit or seasonal pricing.</strong> Per-visit pricing follows the weather. A seasonal contract gives you steady income and the customer a predictable bill, so a small discount can be worth it. Be clear about what happens in a light or heavy winter.</li></ol>
<h2>Example</h2>
<p class="example">1,800 sq ft at 6,000 sq ft per hour is 0.30 hours of clearing. Add 10 minutes of setup and 10 of travel (0.33 hours) for 0.63 hours. At $75 an hour that is $47.50, plus $10 equipment and fuel = <strong>$57.50 per visit</strong>. Twelve visits at a 10% contract discount would be $621.00 for the season. These figures are examples only.</p>
<h2>Write down the rules</h2>
<p>Whatever you charge, put it in writing: what is included, what snow depth triggers a visit, how fast you respond, whether ice melt is extra and what happens if the customer is billed monthly. A short agreement and an invoice for each visit avoid most arguments.</p>
{jobcalc_link()}
{BACK}'''
faqs = [("How much should I charge for snow removal?","It depends on the size of the area, the equipment you use, how long it takes, your travel time and your costs. Work out your hours on the job, multiply by the hourly rate you need, add equipment, fuel and ice melt, and compare with local contractors."),
("Should I charge per visit or for the season?","Both work. Per-visit pricing follows the weather and is simple to explain. A seasonal contract gives you steady income and the customer a predictable bill. Spell out what happens in a light or heavy winter."),
("Should I charge extra for deep snow?","Many contractors do. Heavy, wet or drifted snow takes longer and is harder on equipment. Put the trigger depth and the extra charge in the agreement before the first storm."),
("What should I include in a snow removal agreement?","What areas you clear, how much snow triggers a visit, response time, whether ice melt is included, the price per visit or season, how and when you bill, and what happens if access is blocked."),
("Should I have a minimum charge?","Yes. A short driveway can take less time than loading up and driving there. A minimum keeps every stop worth making."),
("How do I price ice melt or salt?","Add your cost per visit and a markup to cover storage, spreading time and waste. Enter both above to see the effect on your price.")]
js = r'''function run(){var r=SOT.snowPrice({sqft:$('area').value,sqftPerHour:$('sph').value,setupMin:$('setup').value,travelMin:$('travel').value,rate:$('rate').value,deepPct:$('deep').value,equipment:$('equip').value,material:$('material').value,materialMarkupPct:$('markup').value,minimum:$('min').value,contractDiscountPct:$('cdisc').value,pushes:$('pushes').value,months:$('months').value});
$('out').innerHTML='<tr><td>Clearing time</td><td>'+r.clearHours.toFixed(2)+' hours</td></tr><tr><td>Total time on the job</td><td>'+r.hours.toFixed(2)+' hours</td></tr><tr><td>Labor</td><td>'+money(r.labor)+'</td></tr><tr class="big"><td>Price per visit</td><td>'+money(r.price)+'</td></tr><tr class="big"><td>Contract price per visit</td><td>'+money(r.contractVisit)+'</td></tr><tr><td>Season total</td><td>'+money(r.season)+'</td></tr><tr><td>Monthly payment</td><td>'+money(r.monthly)+'</td></tr>'+(r.minApplied?'<tr><td colspan="2">Your minimum charge was used.</td></tr>':'');}
document.querySelectorAll('input').forEach(function(e){e.addEventListener('input',run)});run();'''
calc_page(out,"Snow Removal Price Calculator (Free) | Simple Owner Tools",desc,h1,"Price a plow or shovel visit and a seasonal contract from area, time, equipment and ice melt costs.",body,faqs,js)

# ---------- 3. Auto repair labor rate / job price ----------
out = "auto-repair-labor-rate-calculator.html"
h1 = "Auto Repair Labor Rate and Job Price Calculator"
desc = "Free auto repair labor rate calculator. Find the shop rate you need to cover overhead and profit, then price a repair job with parts markup and shop supplies."
body = f'''{TAG}
<div class="card answer"><strong>Quick answer:</strong> your shop labor rate is <strong>(monthly overhead + technician pay + the profit you want) &divide; billable hours</strong>. Then a repair price is <strong>book hours &times; labor rate + parts with markup + shop supplies</strong>. Use both calculators below.</div>
<div class="card"><h2 style="margin-top:0">1. What labor rate does my shop need?</h2><div class="grid">
{field("overhead","Monthly overhead $","12000","(rent, utilities, insurance, software, front desk, tools)")}
{field("techs","Number of technicians","2")}
{field("techpay","Pay per technician per month $","6500","(wages plus payroll costs)")}
{field("profit","Monthly profit you want $","5000")}
{field("bill","Billable hours per technician per month","120","(hours you actually bill, not hours paid)")}
</div></div>
<div class="card results" aria-live="polite"><table id="out1"></table></div>
<div class="card"><h2 style="margin-top:0">2. How much should I charge for this repair?</h2><div class="grid">
{field("hours","Labor hours","2.5","(book time or your own estimate)")}
{field("rate","Labor rate $ per hour","125","(use the rate from step 1 or your posted rate)")}
{field("parts","Parts cost $","180","(what you pay for them)")}
{field("pmark","Parts markup %","40")}
{field("sup","Shop supplies % of labor","5","(0 if you don't charge it)")}
{field("sublet","Sublet or outside work $","0","(machine shop, alignment, towing)")}
{field("tax","Sales tax on parts %","0","(enter your local rate if you charge it)")}
</div></div>
<div class="card results" aria-live="polite"><table id="out2"></table></div>
<p class="example">All starting numbers are <strong>examples</strong>, not shop averages. Enter your own costs; your area and your shop will be different.</p>
<div class="card cta"><strong>Write it up properly.</strong> The Contractor Paperwork Pack has an estimate, work order, change order, invoice and receipt that add up the totals for you, and they suit repair and service shops.<br>{btn(L("contractor-paperwork-pack"),"Contractor Paperwork Pack")}{best(btn(L("auto-repair-forms-pack"),"Auto Repair Forms Pack",True),btn(L("job-bid-tracker"),"Job &amp; Bid Tracker",True))}</div>
<h2>How to set your shop labor rate</h2>
<ol><li><strong>Add up monthly overhead.</strong> Rent, utilities, insurance, software, equipment payments, advertising, front-desk pay and anything else that is owed whether or not cars come in.</li>
<li><strong>Add technician pay.</strong> Use wages plus payroll taxes and benefits for each technician.</li>
<li><strong>Add the profit you want.</strong> Profit is not what is left over; decide it up front, including your own pay as the owner.</li>
<li><strong>Divide by billable hours.</strong> A technician paid for 160 hours may bill far fewer: waiting on parts, diagnosis you don't charge for, comebacks and slow days. Use the hours you really bill.</li></ol>
<h2>How to price a repair job</h2>
<ol><li><strong>Labor:</strong> hours from a labor guide or your own history, times your labor rate.</li>
<li><strong>Parts:</strong> your cost plus a markup that covers sourcing, returns, warranty and the time spent ordering.</li>
<li><strong>Shop supplies:</strong> rags, cleaners, small hardware. Charge a small percent of labor or a flat fee, if your state and your posted terms allow it.</li>
<li><strong>Sublet and tax:</strong> pass outside work through, and add sales tax where the law says to.</li></ol>
<h2>Example</h2>
<p class="example">Overhead $12,000 + 2 technicians at $6,500 ($13,000) + $5,000 profit = $30,000 a month. With 240 billable hours (2 &times; 120), the rate is $30,000 &divide; 240 = <strong>$125 an hour</strong>. A 2.5-hour job with $180 of parts at a 40% markup: labor $312.50 + parts $252.00 + supplies $15.63 = <strong>$580.13</strong>. Examples only.</p>
{jobcalc_link()}
{BACK}'''
faqs = [("How do I calculate an auto repair shop labor rate?","Add monthly overhead, technician pay and the profit you want, then divide by the total billable hours your technicians produce in a month. The first calculator above does exactly that."),
("What are billable hours?","Hours you actually charge customers for. They are usually fewer than hours paid, because of waiting, unbilled diagnosis, comebacks and slow periods."),
("How much should I mark up parts?","Enough to cover the time to source them, returns and warranty work, and to contribute to profit. Many shops use a sliding scale that gives a higher percentage on cheap parts and a lower one on expensive parts. Check your own costs and local competition."),
("What are shop supplies charges?","A small fee, often a percent of labor with a cap, that covers consumables like cleaners, rags and fasteners. Check your state's rules and show it on the estimate."),
("Should I use book time or actual time?","Many shops quote from a published labor guide so customers get a consistent price however long it really takes. Track your actual hours too, so you can see whether your jobs are profitable."),
("How often should I review my labor rate?","At least once a year, or whenever your rent, wages, insurance or equipment costs change.")]
js = r'''function run(){var a=SOT.shopRate({overhead:$('overhead').value,techs:$('techs').value,techPay:$('techpay').value,profit:$('profit').value,billableHours:$('bill').value});
$('out1').innerHTML='<tr><td>Monthly money the shop needs</td><td>'+money(a.monthlyNeed)+'</td></tr><tr><td>Billable hours per month</td><td>'+a.hoursAvail.toFixed(0)+'</td></tr><tr class="big"><td>Labor rate needed per hour</td><td>'+money(a.rate)+'</td></tr>';
var r=SOT.autoJob({hours:$('hours').value,rate:$('rate').value,parts:$('parts').value,markupPct:$('pmark').value,suppliesPct:$('sup').value,sublet:$('sublet').value,taxPct:$('tax').value});
$('out2').innerHTML='<tr><td>Labor</td><td>'+money(r.labor)+'</td></tr><tr><td>Parts (with markup)</td><td>'+money(r.parts)+'</td></tr><tr><td>Shop supplies</td><td>'+money(r.supplies)+'</td></tr><tr><td>Sublet</td><td>'+money(r.sublet)+'</td></tr><tr><td>Sales tax on parts</td><td>'+money(r.tax)+'</td></tr><tr class="big"><td>Job total</td><td>'+money(r.total)+'</td></tr><tr><td>Profit from parts markup</td><td>'+money(r.partsProfit)+'</td></tr>';}
document.querySelectorAll('input').forEach(function(e){e.addEventListener('input',run)});run();'''
calc_page(out,"Auto Repair Labor Rate & Job Price Calculator (Free) | Simple Owner Tools",desc,h1,"Find the shop labor rate you need, then price a repair with parts markup, shop supplies and tax.",body,faqs,js)

# ---------- 4. Window tint price calculator ----------
out = "window-tint-price-calculator.html"
h1 = "Window Tint Price Calculator: Car, Home and Commercial Film"
desc = "Free window tint price calculator for cars, homes and commercial buildings. Measure windows, add film, labor and a target margin to get a price and price per sq ft."
rows = "".join(f'<tr><td><input id="n{i}" type="text" aria-label="Window group {i} name" placeholder="Window group {i}"></td><td><input id="q{i}" type="number" inputmode="decimal" step="any" aria-label="Quantity {i}"></td><td><input id="w{i}" type="number" inputmode="decimal" step="any" aria-label="Width in inches {i}"></td><td><input id="h{i}" type="number" inputmode="decimal" step="any" aria-label="Height in inches {i}"></td></tr>' for i in range(1,7))
body = f'''{TAG}
<div class="card answer"><strong>Quick answer:</strong> measure each window (width &times; height &divide; 144 = sq ft), add a waste allowance, and price <strong>film + install labor + supplies</strong> at the margin you want. Check the result as a price per sq ft. The calculator below does it for cars, homes and commercial glass.</div>
<div class="card"><h2 style="margin-top:0">Window tint price calculator</h2>
<div><label for="preset">Start from an example</label><select id="preset"><option value="car">Example: 4-door car</option><option value="home">Example: house windows</option><option value="blank">Blank: I'll enter my own</option></select></div>
<h3>Windows (inches)</h3>
<table class="data"><tr><th>Window group</th><th>How many</th><th>Width (in)</th><th>Height (in)</th></tr>{rows}</table>
<p style="font-size:.9rem;color:#5b6775">The sizes in the examples are made-up round numbers, not measurements of any real car or house. Measure the real glass and type your own.</p>
<div class="grid">
{field("film","Film cost $ per sq ft","4","(your cost from the roll or supplier)")}
{field("waste","Film waste allowance %","15","(trimming, mistakes, roll ends)")}
{field("setup","Setup and cleanup (minutes)","30")}
{field("per","Install time per window (minutes)","20")}
{field("remove","Old film removal per window (minutes)","0","(0 if bare glass)")}
{field("rate","Labor cost $ per hour","35","(what an installer costs you)")}
{field("cons","Supplies per job $","8","(slip solution, blades, towels)")}
{field("margin","Target margin %","50","(profit as % of price)")}
{field("min","Minimum job price $","100")}
</div></div>
<div class="card results" aria-live="polite"><table id="out"></table></div>
<p class="example">All starting numbers are <strong>examples</strong>, not market prices. Film prices, install speed and margin differ by film type, region and job, so enter your own.</p>
<div class="card cta"><strong>Quote it and bill it cleanly.</strong> The Contractor Paperwork Pack has an estimate, work order, change order, invoice and receipt with totals that add themselves up. It suits any install trade.<br>{btn(L("contractor-paperwork-pack"),"Contractor Paperwork Pack")}{btn(L("job-bid-tracker"),"Job &amp; Bid Tracker",True)}</div>
<h2>How to price window tint</h2>
<ol><li><strong>Measure the glass.</strong> Width times height in inches, divided by 144, gives square feet for each pane. Group identical windows and enter how many.</li>
<li><strong>Add a waste allowance.</strong> Film is cut from a roll, so you always use more than the glass area. Curved car glass and large commercial panes waste more.</li>
<li><strong>Price the film by area.</strong> Different films (dyed, ceramic, security or privacy for buildings) cost different amounts per sq ft. Enter your actual cost.</li>
<li><strong>Add install time.</strong> A setup time, minutes per window and any old-film removal. Car work is slow per square foot because of curved glass and rear defroster lines; flat building glass is usually faster.</li>
<li><strong>Price for margin, not markup.</strong> Dividing cost by (1 &minus; margin) keeps the profit you intend. A 50% margin means the price is double your cost.</li>
<li><strong>Check price per sq ft and set a minimum.</strong> Compare the per-sq-ft figure with your past jobs, and use a minimum so small jobs still pay.</li></ol>
<h2>Car vs home and commercial tinting</h2>
<p>Vehicle jobs are priced per car, since the number of windows is limited and install time is the main cost. Home and commercial jobs are often quoted by the square foot, because the glass area drives film cost, and access (ladders, lifts, tall panes) drives labor. Use the example presets to see both styles, then replace the numbers with your own.</p>
<p>Check local rules before you tint. Allowed film darkness for vehicle windows varies by state and country, and buildings may have lease, HOA or code rules.</p>
{jobcalc_link()}
{BACK}'''
faqs = [("How much should I charge for window tint?","Work out your film, labor and supplies cost, then divide by (1 minus your target margin). Compare the price per sq ft with your past jobs and local competitors, and set a minimum job price."),
("How do I calculate square feet of window film?","Multiply width by height in inches for each window and divide by 144. Add the windows together, then add a waste allowance for trimming and mistakes."),
("How much film waste should I allow?","It depends on the glass shape and your skill. Curved car glass and large panes waste more. The calculator uses an editable allowance; adjust it to match your own jobs."),
("Is tinting a car priced differently from tinting a house?","Often yes. Cars are usually priced per vehicle because install time is the main cost. Homes and commercial buildings are often quoted per sq ft, with extra for access and old film removal."),
("What is the difference between markup and margin?","Markup is profit as a percent of cost. Margin is profit as a percent of the price. A 100% markup is only a 50% margin. This calculator uses margin."),
("Do I need to charge extra to remove old film?","Usually yes. Removal can take as long as installing new film. Enter minutes per window for removal and the calculator adds it to labor.")]
js = r'''var PRE={car:[['Front doors',2,24,14],['Rear doors',2,22,14],['Rear windshield',1,50,26],['Quarter windows',2,15,12]],
home:[['Standard windows',4,36,60],['Wide windows',2,48,60],['Sliding door',1,72,80]],blank:[]};
function fill(k){var p=PRE[k]||[];for(var i=1;i<=6;i++){var r=p[i-1];$('n'+i).value=r?r[0]:'';$('q'+i).value=r?r[1]:'';$('w'+i).value=r?r[2]:'';$('h'+i).value=r?r[3]:'';}}
function run(){var ws=[];for(var i=1;i<=6;i++)ws.push({qty:$('q'+i).value,w:$('w'+i).value,h:$('h'+i).value});
var r=SOT.tintPrice({windows:ws,filmPerSqft:$('film').value,wastePct:$('waste').value,setupMin:$('setup').value,minPerWindow:$('per').value,removeMin:$('remove').value,rate:$('rate').value,consumables:$('cons').value,marginPct:$('margin').value,minimum:$('min').value});
if(r.error){$('out').innerHTML='<tr><td class="err">'+r.error+'</td></tr>';return;}
$('out').innerHTML='<tr><td>Glass area</td><td>'+r.area.toFixed(1)+' sq ft</td></tr><tr><td>Film to buy (with waste)</td><td>'+r.billed.toFixed(1)+' sq ft</td></tr><tr><td>Film cost</td><td>'+money(r.film)+'</td></tr><tr><td>Install time</td><td>'+(r.minutes/60).toFixed(2)+' hours</td></tr><tr><td>Labor cost</td><td>'+money(r.labor)+'</td></tr><tr><td>Total cost to you</td><td>'+money(r.cost)+'</td></tr><tr class="big"><td>Price to charge</td><td>'+money(r.price)+'</td></tr><tr class="big"><td>Profit</td><td>'+money(r.profit)+'</td></tr><tr><td>Price per sq ft of glass</td><td>'+money(r.perSqft)+'</td></tr>'+(r.minApplied?'<tr><td colspan="2">Your minimum job price was used.</td></tr>':'');}
$('preset').addEventListener('change',function(){fill(this.value);run()});
document.querySelectorAll('input').forEach(function(e){e.addEventListener('input',run)});fill('car');run();'''
calc_page(out,"Window Tint Price Calculator: Car, Home & Commercial (Free) | Simple Owner Tools",desc,h1,"Measure windows, add film, labor and a target margin to price car, home or commercial tint jobs.",body,faqs,js)

# ---------- 5. House cleaning price calculator ----------
out = "house-cleaning-price-calculator.html"
h1 = "House Cleaning Price Calculator: How Much to Charge per Clean"
desc = "Free house cleaning price calculator. Enter home size, cleaning speed, team size, supplies and add-ons to get a price per visit, per sq ft and per month."
body = f'''{TAG}
<div class="card answer"><strong>Quick answer:</strong> price a clean from the time it takes: <strong>(home size &divide; your cleaning speed + add-on time) &times; your hourly rate per cleaner, plus supplies and travel</strong>. Add a charge for add-ons and a minimum. The calculator below shows the per-visit price, the price per sq ft and a monthly total.</div>
<div class="card"><h2 style="margin-top:0">House cleaning price calculator</h2><div class="grid">
{field("sqft","Home size (sq ft)","1800","(cleaned area)")}
{field("speed","Cleaning speed (sq ft per cleaner-hour)","350","(time your own crew; it varies a lot)")}
{field("team","Cleaners on the job","2")}
{field("rate","Rate $ per cleaner-hour","35","(what you charge, covering wages and costs)")}
{field("cond","Extra for heavy condition or deep clean %","0","(first visit, move-out, pets)")}
{field("sup","Supplies per visit $","5")}
{field("travel","Travel and fuel per visit $","5")}
{field("min","Minimum charge per visit $","90")}
{field("disc","Recurring customer discount %","10","(0 for none)")}
{field("vpm","Visits per month","2","(for the monthly total)")}
</div>
<h3>Add-ons</h3>
<table class="data"><tr><th>Add-on</th><th>How many</th><th>Minutes each</th><th>Fee each $</th></tr>
<tr><td>Inside oven</td><td><input id="aq1" type="number" step="any" value="0" aria-label="Oven count"></td><td><input id="am1" type="number" step="any" value="30" aria-label="Oven minutes"></td><td><input id="af1" type="number" step="any" value="35" aria-label="Oven fee"></td></tr>
<tr><td>Inside fridge</td><td><input id="aq2" type="number" step="any" value="0" aria-label="Fridge count"></td><td><input id="am2" type="number" step="any" value="20" aria-label="Fridge minutes"></td><td><input id="af2" type="number" step="any" value="25" aria-label="Fridge fee"></td></tr>
<tr><td>Interior windows</td><td><input id="aq3" type="number" step="any" value="0" aria-label="Window count"></td><td><input id="am3" type="number" step="any" value="5" aria-label="Window minutes"></td><td><input id="af3" type="number" step="any" value="4" aria-label="Window fee"></td></tr>
<tr><td>Laundry loads</td><td><input id="aq4" type="number" step="any" value="0" aria-label="Laundry count"></td><td><input id="am4" type="number" step="any" value="15" aria-label="Laundry minutes"></td><td><input id="af4" type="number" step="any" value="10" aria-label="Laundry fee"></td></tr></table>
</div>
<div class="card results" aria-live="polite"><table id="out"></table></div>
<p class="example">The starting numbers are an <strong>example</strong>, not a market price. Cleaning speed, rates and add-on fees differ by crew, home and region. Enter your own.</p>
<div class="card cta"><strong>Quote, checklist, invoice.</strong> {best("The Cleaning Business Forms Pack has five matching forms for house cleaning: quote, invoice, receipt and a room-by-room checklist, with totals that add themselves up.","Simple Owner Tools makes plain, ready-to-use forms and spreadsheets for small service businesses.")}<br>{best(btn(L("cleaning-business-forms-pack"),"Cleaning Business Forms Pack"),btn(STORE,"Visit the store"))}{btn(L("contractor-paperwork-pack"),"Contractor Paperwork Pack",True)}</div>
<h2>How to price a house cleaning</h2>
<ol><li><strong>Start with home size.</strong> Square footage is a rough guide to how long a clean takes. Bedrooms, bathrooms, clutter and pets matter too, so adjust for them.</li>
<li><strong>Know your own speed.</strong> Track how long each home takes your crew, then divide square feet by cleaner-hours. Use your own number, not someone else's.</li>
<li><strong>Charge per cleaner-hour.</strong> Your rate has to cover wages, payroll costs, insurance, supplies, vehicle, marketing and the time you spend quoting and booking.</li>
<li><strong>Add extras separately.</strong> Ovens, fridges, windows, laundry and similar tasks take extra time. List them as add-ons so customers see what they are paying for.</li>
<li><strong>Charge more for a first or heavy clean.</strong> A first visit or move-out takes longer than regular upkeep. Enter the extra percent to cover it.</li>
<li><strong>Use a minimum and a recurring discount.</strong> A minimum keeps short jobs worth the trip. A discount for regular visits is a common way to win steady work.</li></ol>
<h2>Example</h2>
<p class="example">A 1,800 sq ft home at 350 sq ft per cleaner-hour is 5.14 cleaner-hours, or about 2.6 hours with two cleaners. At $35 per cleaner-hour that is $180, plus $5 supplies and $5 travel = <strong>$190.00 per visit</strong>, or about $0.11 per sq ft. With a 10% recurring discount, twice a month is $342.00. Examples only.</p>
<h2>Hourly, flat rate or per square foot?</h2>
<p>Customers like a flat price for the visit, so quote that. Build it from time and an hourly rate, as above, then check it as a price per sq ft to keep your quotes consistent. For one-time deep cleans and move-outs, many cleaners quote by the hour with an estimate range, because the condition is hard to judge in advance.</p>
{jobcalc_link()}
{BACK}'''
faqs = [("How much should I charge to clean a house?","It depends on the size and condition of the home, how fast your crew works, your team size and your costs. Work out the cleaner-hours the job takes, multiply by your rate per cleaner-hour, and add supplies, travel and add-ons."),
("Should I charge by the hour, flat rate or per square foot?","Quote a flat price per visit, because customers like certainty. Build it from your time and hourly rate, then compare it per sq ft to keep quotes consistent."),
("How do I find my cleaning speed?","Record how long each job takes your crew for a few weeks, then divide the cleaned square feet by cleaner-hours. Use your own average rather than a published figure."),
("Should I charge extra for the first clean or a deep clean?","Many cleaners do, because a first visit or move-out takes longer than regular upkeep. Enter an extra percent for heavy condition to see the effect."),
("How much should I discount for regular customers?","That is your choice. Many cleaning businesses give a small discount for weekly or biweekly visits because recurring work is steadier and cheaper to schedule. Make sure the discounted price still meets your hourly rate."),
("What should my hourly rate cover?","Wages and payroll costs, insurance, supplies, vehicle costs, marketing, booking and quoting time, and profit for the business.")]
js = r'''function run(){var ad=[];for(var i=1;i<=4;i++)ad.push({qty:$('aq'+i).value,minutes:$('am'+i).value,fee:$('af'+i).value});
var r=SOT.cleaningPrice({sqft:$('sqft').value,sqftPerHour:$('speed').value,cleaners:$('team').value,rate:$('rate').value,conditionPct:$('cond').value,supplies:$('sup').value,travel:$('travel').value,minimum:$('min').value,discountPct:$('disc').value,visitsPerMonth:$('vpm').value,addons:ad});
$('out').innerHTML='<tr><td>Cleaner-hours (all cleaners)</td><td>'+r.totalCleanerHours.toFixed(2)+' hours</td></tr><tr><td>Time on site with your team</td><td>'+r.teamHours.toFixed(2)+' hours</td></tr><tr><td>Labor</td><td>'+money(r.labor)+'</td></tr><tr><td>Add-on fees</td><td>'+money(r.addOnFees)+'</td></tr><tr class="big"><td>Price per visit (first clean)</td><td>'+money(r.price)+'</td></tr><tr class="big"><td>Recurring price per visit</td><td>'+money(r.recurring)+'</td></tr><tr><td>Monthly total at the recurring price</td><td>'+money(r.month)+'</td></tr><tr><td>Price per sq ft</td><td>'+money(r.perSqft)+'</td></tr>'+(r.minApplied?'<tr><td colspan="2">Your minimum charge was used.</td></tr>':'');}
document.querySelectorAll('input').forEach(function(e){e.addEventListener('input',run)});run();'''
calc_page(out,"House Cleaning Price Calculator (Free) | Simple Owner Tools",desc,h1,"Price a house clean from size, cleaning speed, team size, supplies and add-ons, with a recurring discount and monthly total.",body,faqs,js)

# ---------- New Year personal line: free monthly budget calculator (added Dec 7, 2026) ----------
# Product links appear only when site_config.json has "newyear_products_live": true (set it after the Gumroad products are published and slugs are known).
out = "monthly-budget-calculator.html"
h1 = "Monthly Budget Calculator: Money In, Money Out and What's Left Over"
desc = "Free monthly budget calculator. Enter your take-home income and your monthly spending by category to see what's left over, your savings rate and your yearly totals."
NY_LIVE = CFG.get("newyear_products_live", False)
ny = CFG.get("newyear_slugs", {})
def ny_link(key, text):
    slug = ny.get(key, "")
    if NY_LIVE and slug and "TBD" not in slug:
        return f'<a class="btn" href="{L(slug)}" data-goatcounter-click="gumroad-{slug}">{text}</a>'
    return ""
ny_buttons = " ".join(x for x in [
    ny_link("budget", "2027 Monthly Budget Spreadsheet"),
    ny_link("savings", "Savings Challenge Tracker"),
    ny_link("sinking", "Sinking Funds Tracker"),
    ny_link("bundle", "New Year Money Bundle")] if x)
ny_cta = (f'<div class="card cta"><strong>Want to track it month by month for the whole year?</strong> The 2027 Monthly Budget Spreadsheet compares planned vs actual for January to December, and the New Year Money Bundle adds a savings challenge tracker, a sinking funds tracker and a debt payoff planner.<br>{ny_buttons}</div>' if ny_buttons else "")
body = f'''{TAG.replace('Guide','Free calculator')}
<div class="card answer"><strong>Quick answer:</strong> <strong>left over = money in &minus; money out</strong>. Count your take-home pay (after taxes) and everything you plan to spend and save, including savings and debt payments. The calculator below does the math as you type.</div>
<div class="card"><h2 style="margin-top:0">Monthly budget calculator</h2><div class="grid">
{field("inc","Money in each month (take-home) $","4000","(paychecks after taxes, plus other income)")}
{field("housing","Housing $","1400","(rent or mortgage, renters or home insurance)")}
{field("util","Bills and utilities $","300","(power, water, phone, internet)")}
{field("food","Food $","600","(groceries and eating out)")}
{field("trans","Transportation $","400","(car payment, gas, insurance, repairs)")}
{field("health","Health $","150")}
{field("debt","Debt payments $","250","(credit cards, student loans)")}
{field("save","Savings and sinking funds $","300")}
{field("fun","Fun and personal $","200")}
{field("other","Other $","100")}
</div></div>
<div class="card results" aria-live="polite"><table id="out"></table></div>
<p class="example">The starting numbers are an <strong>example</strong>. Replace them with your own.</p>
{ny_cta}
<h2>How to make a monthly budget</h2>
<ol><li><strong>Start with take-home pay.</strong> Use what lands in your account after taxes and deductions.</li>
<li><strong>List your spending by category.</strong> Housing, bills, food, transportation, health, debt, fun and other.</li>
<li><strong>Give savings a line.</strong> Treat savings and sinking funds like a bill, so "left over" is money you haven't planned yet.</li>
<li><strong>Compare at the end of the month.</strong> Write down what you actually spent and compare it with the plan.</li></ol>
{BACK}'''
faqs = [
 ("How do I calculate what's left over each month?", "Add up all your take-home income for the month, add up all your spending and savings, and subtract. If the result is negative, you're planning to spend more than comes in."),
 ("What is a savings rate?", "Savings divided by money in. If you save $300 of $4,000, your savings rate is 7.5%. The calculator counts the Savings and sinking funds line."),
 ("Should I use gross or take-home pay?", "Take-home pay, because that's the money you can actually spend or save."),
]
js = r'''
var num=function(v){var n=parseFloat(v);return isFinite(n)?n:0};
function run(){
  var inc=num($('inc').value);
  var ids=['housing','util','food','trans','health','debt','save','fun','other'];
  var out=0; ids.forEach(function(i){out+=num($(i).value)});
  var left=inc-out;
  var rows=[['Total money out each month',money(out)],['Left over each month',money(left)],
            ['Money in per year',money(inc*12)],['Money out per year',money(out*12)],['Left over per year',money(left*12)]];
  if(inc>0){rows.push(['Savings rate (savings line &divide; money in)',(num($('save').value)/inc*100).toFixed(1)+'%'])}
  var h='';rows.forEach(function(r){h+='<tr><td>'+r[0]+'</td><td><strong>'+r[1]+'</strong></td></tr>'});
  $('out').innerHTML=h;
}
document.querySelectorAll('input').forEach(function(e){e.addEventListener('input',run)});run();'''
calc_page(out, "Monthly Budget Calculator (Free) | Simple Owner Tools", desc, h1,
          "Money in, money out, what's left over and your savings rate, for the month and the year.", body, faqs, js)
