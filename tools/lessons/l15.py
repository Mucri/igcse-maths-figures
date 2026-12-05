import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 15
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 15.%d" % k, cap, alt, width)

TT = table(["Stop", "Bus&nbsp;1", "Bus&nbsp;2", "Bus&nbsp;3"], [[r[0]] + [t.replace(" ", "\u00a0") for t in r[1:]] for r in [
    ["Central Station", "06 50", "08 35", "11 20"],
    ["Market", "07 12", "08 57", "11 42"],
    ["Hospital", "07 31", "09 16", "12 01"],
    ["Airport", "08 05", "09 50", "12 35"]]])

obj = objectives([
    dict(code="1.15", name="Time", page="16 (Core) and 36 (Extended)",
         core=[("Calculate with time: seconds (s), minutes (min), hours (h), days, weeks, months, years, including the relationship between units.",
                "1 year = 365 days."),
               ("Calculate times in terms of the 24-hour and 12-hour clock.",
                "In the 24-hour clock, for example, 3.15 a.m. will be denoted by 03 15 and 3.15 p.m. by 15 15."),
               ("Read clocks and timetables.",
                "Includes problems involving time zones, local times and time differences.")],
         ext=[], extra_note="E1.15 has exactly the same wording as C1.15."),
    dict(code="1.16", name="Money", page="16 (Core) and 36 (Extended)",
         core=[("Calculate with money.", ""),
               ("Convert from one currency to another.", "")],
         ext=[], extra_note="E1.16 has exactly the same wording as C1.16.")],
    p("You need Lesson 12 (rates, including exchange rates and pay), Lesson 13 (percentages, discount, profit and loss) and Lesson 14 (interpreting the calculator display for time and money). You should also know:") +
    ul(["1 minute = 60 seconds, 1 hour = 60 minutes, 1 day = 24 hours, 1 week = 7 days, 1 year = 12 months = 365 days",
        "that money is written to 2 decimal places, e.g. 4.80 dollars"]))

intro = card(h2("Introduction") +
    p("Time and money are the two measures everyone uses every day. A train timetable, a flight across time zones, a payslip, a shop receipt and a currency exchange at an airport all need careful arithmetic with units that do not work in tens: there are 60 minutes in an hour, 24 hours in a day, and many different currencies.") +
    p("The main skill is to <strong>work in one unit at a time</strong>: change hours and minutes carefully, count on through midnight or noon, and change all amounts to the same currency before you compare or add them.") +
    p("In this lesson you will convert between units of time, use the 24-hour and 12-hour clocks, read clocks and timetables, solve time-zone problems, and calculate with money: totals, discounts, profit and loss, pay, and currency conversion."))

s1 = card(h2("1. Calculating with Time") +
    table(["Unit", "Equivalent"], [
        ["1 minute", "60 seconds"], ["1 hour", "60 minutes = 3600 seconds"], ["1 day", "24 hours"],
        ["1 week", "7 days"], ["1 year", "12 months = 365 days (about 52 weeks)"]]) +
    p("To find a time interval, <strong>count on</strong> in steps: up to the next whole hour, then whole hours, then the remaining minutes. Do not subtract times as if they were decimals.") +
    worked(1, p("(a) Change 3 hours 25 minutes into minutes. &nbsp;(b) Change 2 days 5 hours into hours. &nbsp;(c) How many seconds are there in 2 hours 15 minutes? &nbsp;(d) A film lasts 135 minutes. Write this in hours and minutes. &nbsp;(e) Change 17 minutes into hours, correct to 2 decimal places."),
           p("(a) 3 × 60 + 25 = <strong>205 minutes</strong>. &nbsp;(b) 2 × 24 + 5 = <strong>53 hours</strong>.") +
           p("(c) 2 h 15 min = 135 min, and 135 × 60 = <strong>8100 seconds</strong>.") +
           p("(d) 135 ÷ 60 = 2 remainder 15, so <strong>2 hours 15 minutes</strong>.") +
           p("(e) 17 ÷ 60 = 0.2833&hellip; = <strong>0.28 hours</strong>.") +
           p("Check (d): 2 × 60 + 15 = 135 ✓. Note that 135 ÷ 60 = 2.25 on a calculator, and 0.25 h is 15 min, not 25 min.", "color:#4A5568;")) +
    h3("The 24-hour and 12-hour clocks") +
    p("The 12-hour clock uses a.m. (midnight to noon) and p.m. (noon to midnight). The 24-hour clock uses four digits from 00 00 to 23 59: for p.m. times add 12 to the hour, except from 12 noon to 12 59 p.m. Midnight is 00 00 (Figure 15.1).") +
    fig("fig15-1-clock.png", 1, "Reading an analogue clock, and the same reading in the morning and in the afternoon.",
        "An analogue clock with the hour hand between 3 and 4 and the minute hand on 9, showing 3.45. Text: morning 3.45 a.m. = 03 45; afternoon 3.45 p.m. = 15 45. 24-hour clock: add 12 to p.m. hours, but 12.30 p.m. = 12 30 and 12.30 a.m. = 00 30.", 720) +
    worked(2, p("(a) Write 2.30 p.m. and 9.45 a.m. in the 24-hour clock. &nbsp;(b) Write 16 05 in the 12-hour clock. &nbsp;(c) What time is it 3 hours after 22 15? &nbsp;(d) A train leaves at 10.30 a.m. and arrives at 1.15 p.m. How long is the journey?"),
           p("(a) <strong>14 30</strong> and <strong>09 45</strong>. &nbsp;(b) 16 − 12 = 4, so <strong>4.05 p.m.</strong>") +
           p("(c) 22 15 + 3 h passes midnight: 22 15 → 00 15 (2 h) → <strong>01 15</strong> the next day.") +
           p("(d) Count on: 10 30 → 11 00 (30 min) → 13 00 (2 h) → 13 15 (15 min). Total <strong>2 hours 45 minutes</strong>.") +
           p("Check (d): 13 15 − 10 30 as times; 2 h 45 min after 10 30 is 13 15 ✓.", "color:#4A5568;")) +
    note("Take care", "13 15 − 10 30 is <strong>not</strong> 2 h 85 min or 2.85 h. Times are not decimals: count on through the hour."))

s2 = card(h2("2. Timetables and Time Zones") +
    p("A timetable lists the times when each bus, train or flight reaches each stop. Read down a column to follow one journey; read across a row to see all the departures from one stop.") +
    TT +
    worked(3, p("Use the bus timetable above.") +
              p("(a) How long does the journey from Central Station to Airport take?") +
              p("(b) Amina arrives at the Market stop at 08 40. How long must she wait for the next bus, and when will she reach the Airport?"),
           p("(a) 06 50 to 08 05: 06 50 → 07 00 (10 min) → 08 00 (1 h) → 08 05 (5 min) = <strong>1 hour 15 minutes</strong>. (The same for every bus.)") +
           p("(b) The next bus at the Market is at 08 57, so she waits <strong>17 minutes</strong> and reaches the Airport at <strong>09 50</strong>.") +
           p("Check (a): Bus 3, 11 20 to 12 35, is also 1 h 15 min ✓.", "color:#4A5568;")) +
    p("Countries use different <strong>local times</strong>. When it is 12 00 noon in Santiago (Chile), it is 17 00 in Cairo (Egypt) and 00 00 midnight in Tokyo (Japan), as Figure 15.2 shows. For a flight, work out the arrival time in the departure city&rsquo;s time, then add or subtract the time difference.") +
    fig("fig15-2-time-zones.png", 2, "Local times at the same moment in Santiago, Cairo and Tokyo.",
        "Three 24-hour time lines. Santiago 12 00 noon; Cairo 17 00 (5 p.m.); Tokyo 00 00 midnight. Caption: at the same moment Cairo is 5 hours ahead of Santiago and Tokyo is 7 hours ahead of Cairo.", 720) +
    worked(4, p("Tokyo is 7 hours ahead of Cairo. A flight from Cairo to Tokyo departs at 23 40 Cairo local time and takes 11 hours 50 minutes. What is the local time in Tokyo when it arrives?"),
           p("Method 1: arrival in Cairo time: 23 40 → 00 40 (+1 h) → 10 40 (+10 h) → 11 30 (+50 min). Then add 7 h: <strong>18 30</strong> Tokyo time, the next day.") +
           p("Method 2: departure in Tokyo time is 23 40 + 7 h = 06 40; then 06 40 + 11 h 50 min = <strong>18 30</strong>.") +
           p("Check: both methods agree ✓.", "color:#4A5568;")) +
    note("Take care", "&ldquo;Ahead&rdquo; means the clocks show a later time: going to a place that is ahead, <strong>add</strong> the difference; going to a place that is behind, <strong>subtract</strong> it. Watch for the date changing at midnight."))

s3 = card(h2("3. Calculating with Money") +
    p("Money is written to 2 decimal places. Make sure all amounts are in the <strong>same currency</strong> before you add, subtract or compare them. A <strong>discount</strong> is an amount taken off a price, often given as a percentage of the original price; <strong>sales tax</strong> or a <strong>service charge</strong> is a percentage added on. Profit and loss are found from the <strong>cost price</strong> and <strong>selling price</strong> (Lesson 13).") +
    worked(5, p("(a) A product costs 100 dollars. There is a 10% discount, and then 5% sales tax is added to the discounted price. Work out the final price.") +
              p("(b) A book&rsquo;s price is reduced from 12.99 dollars to 9.50 dollars. Work out the discount, and the percentage discount correct to the nearest per cent.") +
              p("(c) Ingrid is paid 15.75 dollars per hour. She works 8 hours a day for 5 days. She spends 68.50 dollars that week on transport to work. Work out her pay for the week and the percentage of it she spends on transport, correct to 3 significant figures.") +
              p("(d) The exchange rate is 1 US dollar (USD) = 0.85 euros (EUR). Change 100 USD into euros."),
           p("(a) Discounted price = 100 × 0.9 = 90 dollars; with tax 90 × 1.05 = <strong>94.50 dollars</strong>.") +
           p("(b) Discount = 12.99 − 9.50 = <strong>3.49 dollars</strong>; 3.49/12.99 × 100 = 26.86&hellip; = <strong>27%</strong>.") +
           p("(c) Daily pay 15.75 × 8 = 126 dollars; weekly pay 126 × 5 = <strong>630 dollars</strong>. Transport: 68.50/630 × 100 = 10.87&hellip; = <strong>10.9%</strong>.") +
           p("(d) 100 × 0.85 = <strong>85 EUR</strong>.") +
           p("Check (a): the final price is not 100 × 0.95 = 95 dollars, because the 5% tax is on 90, not on 100 ✓.", "color:#4A5568;")) +
    note("Take care", "To change <strong>back</strong> from euros to dollars with 1 USD = 0.85 EUR, divide by 0.85. Ask yourself whether the answer should be more or less than the amount you started with."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A bus leaves at 11 20 and arrives at 13 05, so the journey takes 13.05 − 11.20 = 1.85 hours, which is 1 hour 85 minutes.&rdquo;",
     "Count on: 11 20 → 12 00 (40 min) → 13 00 (1 h) → 13 05 (5 min), so the journey takes <strong>1 hour 45 minutes</strong>."),
    ("&ldquo;A 10% discount followed by 5% tax is the same as a 5% discount.&rdquo;",
     "Use multipliers: 0.9 × 1.05 = 0.945, so the final price is <strong>94.5%</strong> of the original, a 5.5% reduction overall.")])

apps = applications([
    ("Travel", "Travellers plan connections with timetables and work out arrival times across time zones, including when the date changes."),
    ("Work and pay", "Hourly pay, overtime, weekly wages and annual salaries all need careful calculation with time and money."),
    ("Shopping", "Shoppers compare sale prices, discounts and taxes, and check receipts and change."),
    ("International business", "Companies convert prices between currencies with exchange rates and schedule meetings across time zones.")])

summ = summary([
    "Learn the time units: 60 s = 1 min, 60 min = 1 h, 24 h = 1 day, 7 days = 1 week, 365 days = 1 year.",
    "Find time intervals by counting on through the hour; times are not decimals.",
    "24-hour clock: four digits from 00 00 to 23 59; add 12 to p.m. hours (except 12 noon to 12 59).",
    "Read down a timetable column for one journey; read across a row for one stop.",
    "Time zones: add the difference when going to a place ahead, subtract when going to a place behind.",
    "Money: same currency, 2 decimal places; discounts are subtracted, taxes and service charges added.",
    "Currency conversion: multiply by the rate one way, divide by it to change back."])

prac = practice([
    (p("(a) Change 2 days 5 hours into hours.") +
     p("(b) How many seconds are there in 2 hours 15 minutes?") +
     p("(c) A film lasts 135 minutes. Write this time in hours and minutes."),
     "(a) 53 hours &nbsp;(b) 8100 seconds &nbsp;(c) 2 hours 15 minutes"),
    (p("(a) Write 9.45 a.m. and 7.20 p.m. in the 24-hour clock.") +
     p("(b) Write 16 05 in the 12-hour clock.") +
     p("(c) What time is it 3 hours after 22 15?") +
     p("(d) The hour hand of a clock is between 10 and 11 and the minute hand points to 6. What time does it show?"),
     "(a) 09 45 and 19 20 &nbsp;(b) 4.05 p.m. &nbsp;(c) 01 15 &nbsp;(d) 10.30"),
    (p("Use the bus timetable.") + TT +
     p("(a) The bus that leaves Central Station at 08 35 arrives at the Hospital at what time?") +
     p("(b) How long does the journey from the Market to the Airport take?") +
     p("(c) Kwame must be at the Airport by 12 15. What is the latest bus he can catch from Central Station?"),
     "(a) 09 16 &nbsp;(b) 08 57 to 09 50: <strong>53 minutes</strong> &nbsp;(c) the <strong>08 35</strong> (the 11 20 bus arrives at 12 35, too late)"),
    (p("(a) Change 500 US dollars into British pounds, given that 1 USD = 0.75 GBP.") +
     p("(b) A meal costs 35 dollars for food and 12 dollars for drinks. A 10% service charge is added. Work out the total cost.") +
     p("(c) Leo buys a laptop for 800 dollars and sells it for 720 dollars. Calculate his percentage loss."),
     "(a) 500 × 0.75 = <strong>375 GBP</strong> &nbsp;(b) 47 × 1.1 = <strong>51.70 dollars</strong> &nbsp;(c) loss 80; 80/800 × 100 = <strong>10%</strong>"),
    (p("In December, London is 3 hours behind Nairobi.") +
     p("(a) A flight leaves Nairobi at 22 50 local time and takes 8 hours 25 minutes. Work out the local time in London when it arrives.") +
     p("(b) The ticket costs 650 British pounds (GBP). The exchange rate is 1 GBP = 165 Kenyan shillings (KES). Work out the cost of the ticket in Kenyan shillings.") +
     p("(c) At London airport a drink costs 3.60 GBP. Work out this cost in Kenyan shillings."),
     "(a) Nairobi time 22 50 + 8 h 25 min = 07 15 the next day; London time 07 15 − 3 h = <strong>04 15</strong> &nbsp;(b) 650 × 165 = <strong>107 250 KES</strong> &nbsp;(c) 3.60 × 165 = <strong>594 KES</strong>")])

book = bookrefs([{'section': 'Section 1.8 <em>Mixed problems</em>: time and timetables', 'pages': '40&ndash;41', 'exercise': 'Exercises 30&ndash;32 (pages 40&ndash;41)'}, {'section': 'Section 1.5 <em>Ratio and proportion</em>: foreign exchange', 'pages': '24&ndash;25', 'examples': 'Example on page 25', 'exercise': 'Exercise 19 (page 25)'}, {'section': 'Section 1.6 <em>Percentages</em>: simple interest, compound interest and income tax', 'pages': '32&ndash;35', 'examples': 'Examples on pages 33&ndash;35', 'exercise': 'Exercise 25 (page 33) and Exercise 27 (page 35)'}])
res = resources(book, "C1.15 / E1.15 and C1.16 / E1.16", "16 (Core) and 36 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 16: Exponential Growth and Decay",
                     "You will use multipliers to model growth and decay over many periods, such as population change and depreciation.")]
HTML = lesson(N, "Time and Money", "Topic 1: Number &middot; Lesson 15", parts)
