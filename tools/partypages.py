# Holiday party-game how-to pages (exec'd from gen.py, after calcpages.py). Added Dec 8, 2026.
# Each page: honest how-to content + ONE game from the paid pack explained free as a sample + link to the paid pack.
# Never put the whole pack on the page (Brett does not want free products).
# Provides PARTY_PAGES = [(filename, title, desc, h1, card_blurb)] for the index and sitemap.
PARTY_PAGES = []
LASTMOD = globals().get("LASTMOD", {})
def party_art(out, h1, desc, date):
    a = article(out, h1, desc); a["datePublished"] = date; a["dateModified"] = date
    a["image"] = BASE + "img/" + out.replace("-printable.html", "-whats-inside.jpg")
    return a
def party_page(out, title, desc, h1, blurb, body, faqs, date="2026-12-08"):
    page(out, title, desc, h1, body, faqs, "", party_art(out, h1, desc, date))
    PARTY_PAGES.append((out, title, desc, h1, blurb)); LASTMOD[out] = date
PTAG = '<p style="color:#5b6775;margin-top:0">Party guide &middot; Simple Owner Tools</p>'
def whats_inside(img, alt):
    return f'<p><img src="img/{img}" alt="{alt}" width="1000" height="1000" loading="lazy" style="width:100%;height:auto;border:1px solid #dde3ea;border-radius:10px;background:#fff"></p>'

# ---------- 1. Christmas party games ----------
XMAS = L("oinjga")
out = "christmas-party-games-printable.html"
h1 = "Christmas Party Games (Printable): How to Plan Games for Family and Office Parties"
desc = "How to run Christmas party games for family, kids or the office: how many games to plan, which games fit your group size and ages, a party timeline, plus a free Gift Exchange Dice game."
xmas_cta = f'''<div class="card cta"><strong>Want the rest of the games ready to print?</strong> The Christmas Party Games Printable Pack has 10 games on 14 US Letter pages: Christmas Trivia (20 questions + answer key), Would You Rather cards, Find the Guest Bingo, Draw It! cards, Holiday Charades cards, Word Scramble (+ answer key), Letter Dash, Who Knows the Host?, the Gift Exchange Dice chart below, and a Christmas Scavenger Hunt, plus a How to Play page and a score sheet. Instant PDF download, $6.99.<br><a class="btn" href="{XMAS}">Get the Christmas Party Games Pack ($6.99)</a></div>'''
body = f'''{PTAG}
<div class="card answer"><strong>Quick answer:</strong> for a 2 to 3 hour Christmas party, plan <strong>3 or 4 games of about 15 to 20 minutes each</strong>: an easy mingle game while people arrive, one team game once everyone is there, the gift exchange, and a quiet pen-and-paper game for anyone who wants to sit down. Print everything the day before and keep a pen for every guest.</div>
<h2>How many games to plan (and when to play them)</h2>
<p>Most parties need fewer games than you think. People came to eat and talk, so games work best as short breaks, not the whole night. Here is a simple timeline for a 3-hour party:</p>
<table class="data"><tr><th>Time</th><th>What to play</th><th>Why it works here</th></tr>
<tr><td>First 30 minutes</td><td>A mingle game, like Find the Guest Bingo</td><td>Guests can join whenever they walk in, and it gets people talking.</td></tr>
<tr><td>After food</td><td>A team game, like charades or a drawing game</td><td>Everyone is in one room and has energy. 15 to 20 minutes is plenty.</td></tr>
<tr><td>Middle</td><td>Trivia or a word game on paper</td><td>Gives people a chance to sit, and kids can play in pairs with an adult.</td></tr>
<tr><td>Last hour</td><td>The gift exchange</td><td>Keeps people around until the end. Set a timer so it doesn't drag.</td></tr></table>
<h2>Pick games by group size</h2>
<ul><li><strong>3 to 5 people:</strong> everyone plays every round. Would You Rather, trivia and word games work well. Skip team games, which need at least 4 people per side to be fun.</li>
<li><strong>6 to 12 people:</strong> the easiest size. Split into 2 teams for charades or drawing games, and play a mingle game like bingo when people arrive.</li>
<li><strong>13 to 30 people (big family or office party):</strong> pick games where everyone plays at once on their own sheet, like trivia, word scramble or a mingle bingo. Read the answers out loud from the front. For the gift exchange, use a timer so 20 people don't take an hour.</li></ul>
<h2>Pick games by age</h2>
<ul><li><strong>Young kids (about 5 to 7):</strong> games with pictures and actions instead of reading: drawing games, charades and a scavenger hunt around the house. Pair them with an older kid or adult for anything written.</li>
<li><strong>Kids 8 and up:</strong> trivia, word scrambles and bingo work on their own.</li>
<li><strong>Teens and adults:</strong> faster word games (like a scattergories-style letter game) and games about the people in the room, like guessing the host's answers.</li>
<li><strong>Mixed ages:</strong> make teams that mix kids and grown-ups, so nobody is left out and the kids get help reading.</li></ul>
<h2>Tips for an office Christmas party</h2>
<ul><li><strong>Keep it optional and short.</strong> Two games plus a gift exchange is enough for a lunch or after-work party.</li>
<li><strong>Avoid games that put people on the spot.</strong> Pick games where people play as a team or on paper, and skip personal or embarrassing questions.</li>
<li><strong>Set a gift price limit</strong> (for example $10 or $20) so nobody feels awkward.</li>
<li><strong>Have small prizes ready,</strong> like candy, a gift card or first pick from the snack table.</li></ul>
<h2>What you need</h2>
<p>A printer and regular paper (cardstock is nice for cut-apart cards), a pen for every guest, scissors, a phone timer, and one regular six-sided die if you play the gift exchange game below. Print one game sheet per player for written games and one set of cards for card games.</p>
<h2>Free game: Gift Exchange Dice</h2>
<div class="card"><p style="margin-top:0">This is one of the 10 games from our printable pack, explained in full so you can play it tonight. It's a white elephant style swap: you roll a die to see what happens to the gifts. <strong>Ages 6+ &middot; 4 to 20 players &middot; about 10 minutes.</strong> You need one wrapped gift per person and one regular six-sided die.</p>
<table class="data"><tr><th>Roll</th><th>What happens</th></tr>
<tr><td>1 &middot; Swap</td><td>Trade the gift in your hands with any player you choose.</td></tr>
<tr><td>2 &middot; Pass Left</td><td>Everyone passes the gift they hold one person to the left.</td></tr>
<tr><td>3 &middot; Steal</td><td>Take any wrapped gift from the table or from another player. Give them yours.</td></tr>
<tr><td>4 &middot; Pass Right</td><td>Everyone passes the gift they hold one person to the right.</td></tr>
<tr><td>5 &middot; Keep It</td><td>Lucky you. Hold on tight. Nothing changes.</td></tr>
<tr><td>6 &middot; Open One</td><td>Open the gift in your hands now. Opened gifts can still be stolen!</td></tr></table>
<p><strong>The rules</strong></p>
<ol><li>Everyone brings one wrapped gift (set a price limit, like $10 or $20) and puts it on the table.</li>
<li>Sit in a circle. Each player picks a gift from the table to hold. Do not open it yet.</li>
<li>Set a timer for 10 minutes. Take turns rolling one regular die and do what the chart says.</li>
<li>When the timer ends, finish the turn. Everyone opens the gift they are holding. No more swaps!</li>
<li>Tip: for small groups (4 or fewer), set the timer for 6 minutes.</li></ol></div>
{xmas_cta}
<h2>What's in the full pack</h2>
{whats_inside("christmas-party-games-whats-inside.jpg", "Preview of the pages in the Christmas Party Games Printable Pack: trivia, would you rather, bingo, draw it, charades, letter dash, gift exchange dice and scavenger hunt")}
<p>Every game has its rules printed at the top of the page, and the answer key is on the last page so you can leave it out when you print guest copies. The pack is a digital download only; nothing ships. You can print as many copies as you need for your own parties.</p>
{BACK}'''
faqs = [
 ("How many games should I plan for a Christmas party?", "For a 2 to 3 hour party, 3 or 4 games of about 15 to 20 minutes each is plenty: a mingle game as people arrive, a team game, a quiet paper game and the gift exchange."),
 ("What Christmas games work for a big group or office party?", "Games where everyone plays at once on their own sheet, like trivia, a word scramble or a mingle bingo, plus a timed gift exchange. Keep games optional and skip anything that puts people on the spot."),
 ("What Christmas games are good for young kids?", "Games with pictures and actions instead of reading, like drawing games, charades and a scavenger hunt. Pair young kids with an older player for written games."),
 ("How does the gift exchange dice game work?", "Everyone holds a wrapped gift and takes turns rolling one die: 1 swap, 2 pass left, 3 steal, 4 pass right, 5 keep it, 6 open it. When a 10-minute timer ends, everyone opens what they are holding."),
]
party_page(out, "Christmas Party Games Printable: Family & Office Party Ideas | Simple Owner Tools", desc, h1,
  "How many games to plan, games by group size and age, a party timeline and a free Gift Exchange Dice game.", body, faqs)

# ---------- 2. New Year's Eve party games ----------
NYE = L("ohlrwz")
out = "new-years-eve-party-games-printable.html"
h1 = "New Year's Eve Party Games (Printable): How to Fill the Hours Until Midnight"
desc = "How to plan New Year's Eve party games for family, kids or friends: an hour-by-hour plan to midnight, games by group size and age, tips for kids, plus a free Resolution Guess game."
nye_cta = f'''<div class="card cta"><strong>Want the rest of the games ready to print?</strong> The New Year's Eve Party Games Printable Pack has 10 games on 15 US Letter pages: New Year's Trivia (20 questions + answer key), 2027 Predictions cards, the Resolution Guess slips and guess sheet below, Find the Guest Bingo, My Year in Review, Would You Rather cards, 60-Second Challenges cards, Countdown Charades cards, Word Scramble (+ answer key) and Letter Dash, plus a How to Play page and a score sheet. Instant PDF download, $6.99.<br><a class="btn" href="{NYE}">Get the New Year's Eve Party Games Pack ($6.99)</a></div>'''
body = f'''{PTAG}
<div class="card answer"><strong>Quick answer:</strong> a New Year's Eve party is long, so spread <strong>4 or 5 short games</strong> across the night: a mingle game as people arrive, trivia or a team game mid-evening, something reflective (like resolutions or predictions) about an hour before midnight, and fast, loud games in the last 15 minutes before the countdown.</div>
<h2>An hour-by-hour plan to midnight</h2>
<p>Here's a simple plan for a party that starts at 8 PM. Slide the times if you start earlier.</p>
<table class="data"><tr><th>Time</th><th>What to play</th><th>Why it works here</th></tr>
<tr><td>8:00 PM</td><td>A mingle game, like Find the Guest Bingo</td><td>People can join as they arrive and it breaks the ice.</td></tr>
<tr><td>9:00 PM</td><td>Trivia or a word game</td><td>Everyone is there and fed. Play in teams so kids and adults can mix.</td></tr>
<tr><td>10:00 PM</td><td>A team game, like charades or Would You Rather</td><td>Gets people up and laughing when energy starts to dip.</td></tr>
<tr><td>11:00 PM</td><td>Resolutions and predictions (like the free game below)</td><td>A calmer game that gets people talking about the year ahead.</td></tr>
<tr><td>11:40 PM</td><td>Quick beat-the-clock challenges</td><td>Short, loud rounds fill the last minutes, then stop for the countdown.</td></tr></table>
<h2>Pick games by group size</h2>
<ul><li><strong>Just your family (3 to 5 people):</strong> everyone plays every round. Trivia, a year-in-review share and predictions work well with a small group.</li>
<li><strong>6 to 12 people:</strong> split into 2 teams for charades, and play guessing games like the one below, which are more fun with more people.</li>
<li><strong>A big party (13+):</strong> pick games everyone can play at once on their own sheet, like trivia, bingo or a word scramble, and read answers from the front.</li></ul>
<h2>Pick games by age (and what to do with kids)</h2>
<ul><li><strong>Young kids:</strong> action games with simple rules, like charades and quick challenges. Many families hold an early "midnight" countdown at 8 or 9 PM so young kids can celebrate before bed.</li>
<li><strong>Kids 8 and up:</strong> trivia, bingo and word scrambles, on a team with a grown-up if the questions are hard.</li>
<li><strong>Teens and adults:</strong> guessing games about the people in the room, year-in-review prompts and predictions to open next year.</li></ul>
<h2>What you need</h2>
<p>A printer and regular paper, a pen for every guest, scissors, a bowl, and a phone timer. For predictions games, an envelope to seal them in until next New Year's Eve.</p>
<h2>Free game: Resolution Guess</h2>
<div class="card"><p style="margin-top:0">This is one of the 10 games from our printable pack, explained in full so you can play it tonight with plain paper. <strong>Ages 8+ &middot; 5 or more players &middot; about 15 to 20 minutes.</strong> You need a slip of paper and a pen for each guest, and a bowl.</p>
<ol><li><strong>Write.</strong> Each guest secretly writes one resolution for 2027 on a slip, starting with "My resolution for 2027 is..." Number the slips (Slip #1, #2 and so on). Fold them and put them in a bowl.</li>
<li><strong>Read.</strong> The host reads the slips out loud, one at a time.</li>
<li><strong>Guess.</strong> As each slip is read, everyone writes down the slip number and who they think wrote it.</li>
<li><strong>Reveal.</strong> After all the slips are read, each writer stands up and reveals theirs.</li>
<li><strong>Score.</strong> 1 point for each right guess. Most points wins.</li></ol>
<p>Tip: tell guests that funny resolutions count too. It makes the guessing harder and the reveal more fun.</p></div>
{nye_cta}
<h2>What's in the full pack</h2>
{whats_inside("new-years-eve-party-games-whats-inside.jpg", "Preview of the pages in the New Year's Eve Party Games Printable Pack: trivia, 2027 predictions, resolution guess, bingo, year in review, 60-second challenges, charades and letter dash")}
<p>Every game has its rules printed at the top of the page, and the answer key is on the last page so you can leave it out when you print guest copies. The pack is a digital download only; nothing ships. You can print as many copies as you need for your own parties.</p>
{BACK}'''
faqs = [
 ("How many games do I need for a New Year's Eve party?", "4 or 5 short games spread across the night is enough: a mingle game as people arrive, trivia or a team game, a resolutions or predictions game around 11 PM, and quick challenges right before the countdown."),
 ("What New Year's Eve games are good for kids?", "Simple action games like charades and beat-the-clock challenges. Many families also hold an early countdown at 8 or 9 PM so young kids can celebrate before bed."),
 ("How do you play the resolution guessing game?", "Everyone secretly writes a resolution on a numbered slip and puts it in a bowl. The host reads each one aloud, players write who they think wrote it, then the writers reveal. 1 point per right guess."),
 ("What can we do in the last few minutes before midnight?", "Short, fast games that are easy to stop, like 60-second challenges. Then put everything down for the countdown."),
]
party_page(out, "New Year's Eve Party Games Printable: Family Party Ideas | Simple Owner Tools", desc, h1,
  "An hour-by-hour plan to midnight, games by group size and age, ideas for kids and a free Resolution Guess game.", body, faqs)
