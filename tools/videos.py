"""Checked videos per lesson: V[n] = list of dict(id, title, channel, length, section, look).
Rule: at most 3 per lesson, each 10:00 or shorter, embedding allowed. Check the Wix article's own video first.
How checked: in Chrome, on https://www.youtube.com/robots.txt (no video opened or played), fetch('/watch?v=ID')
and read lengthSeconds, ownerChannelName, playableInEmbed and playabilityStatus. Search with fetch('/results?search_query=...').
Without Chrome: WebFetch the watch page; if the length cannot be confirmed, leave the video out and note it in PROGRESS.md."""

V = {
 # L1 checked 5 Dec 2026. Wix C1.1 video 4sGdVSdckbk (youeducate) is 12:08, over the limit, so not used.
 1: [dict(id="JXgduTLVjdg", title="GCSE Maths - Types of Numbers", channel="Cognito", length="6:45",
          section="1. Number Families", look="Covers the definitions of natural numbers, integers, primes, squares and cubes, rational and irrational numbers."),
     dict(id="cHRxksSFves", title="Prime factor trees - finding HCF + LCM (N)", channel="Mathsbuddy", length="5:33",
          section="2. Factors, Multiples and Prime Factors", look="Watch how the Venn diagram of prime factors gives both the HCF and the LCM."),
     dict(id="weiy8z-e-sg", title="Rational and irrational numbers - Corbettmaths", channel="corbettmaths", length="2:46",
          section="3. Rational Numbers, Irrational Numbers and Reciprocals", look="")],

 # L2-L11 checked 5 Dec 2026 in Chrome (lengthSeconds, playableInEmbed, status OK); none over 10:00.
 2: [
     dict(id='NX67x1d4k5Y', title='Set Notation | Numbers | Maths | FuseSchool', channel='FuseSchool - Global Education', length='5:29',
          section='1. Set Language and Notation', look='The set notation and symbols used in exam questions.'),
     dict(id='i90-2GwWoVE', title='Venn diagrams - Notation and Symbols used : ExamSolutions Maths Revision', channel='ExamSolutions', length='6:01',
          section='2. Venn Diagrams for Two Sets', look='How each region of a Venn diagram is described in set notation.'),
     dict(id='8WXN3IMbqeQ', title='Sets and Venn Diagrams | IGCSE MATH (0580) PAST PAPER QUESTIONS', channel='Study with Milya', length='3:04',
          section='3. Venn Diagrams for Three Sets (Extended)', look='Worked 0580 past-paper questions on sets.'),
 ],
 3: [
     dict(id='UyM8hIogVOA', title='Squares, Cubes and Roots | GCSE Maths', channel='GCSE Maths Rocket', length='5:09',
          section='1. Squares and Square Roots', look='Squares, cubes and their roots, with and without a calculator.'),
     dict(id='qd9PvihkdS4', title='How to Estimate the Square Root of Non-Square Numbers', channel='Cognito', length='2:20',
          section='3. Other Powers and Roots', look=''),
 ],
 4: [
     dict(id='-Xt4UDk7Kzw', title='Converting Between Fractions, Decimals, and Percentages', channel='Professor Dave Explains', length='5:20',
          section='3. Converting Between Fractions, Decimals and Percentages', look=''),
     dict(id='RCnSGUpoKbE', title='How to Convert Recurring Decimals to Fractions', channel='Cognito', length='6:19',
          section='4. Recurring Decimals (Extended)', look='The algebraic method for turning a recurring decimal into a fraction.'),
 ],
 5: [
     dict(id='gOmj58JdxL8', title='Ordering fractions decimals percentages - Corbettmaths', channel='corbettmaths', length='4:02',
          section='2. Ordering Fractions and Mixed Quantities', look='Convert everything to decimals first, then order.'),
 ],
 6: [
     dict(id='70cAYYCJBuQ', title='How to use BODMAS (Order of Operations)', channel='Cognito', length='6:19',
          section='3. The Order of Operations', look=''),
     dict(id='if8ZsZXhQJE', title='Order of Operations - Corbettmaths', channel='corbettmaths', length='4:55',
          section='3. The Order of Operations', look='More examples, including negative numbers and brackets.'),
 ],
 7: [
     dict(id='ZLlwb4syPx4', title='Introduction to Powers/Indices & 3 Basic Rules', channel='Cognito', length='3:28',
          section='1. Positive, Zero and Negative Indices', look=''),
     dict(id='op6-3ucret0', title='Laws of Indices | GCSE Maths', channel='Brainstorm - Maths and Science', length='6:30',
          section='2. The Rules of Indices', look='All the index laws, including negative and fractional indices.'),
 ],
 8: [
     dict(id='H3ewmorcYjU', title='What is Standard Form (also known as Scientific Notation)?', channel='Cognito', length='5:19',
          section='1. Writing Numbers in Standard Form', look=''),
     dict(id='7ntBEElJdmo', title='Calculating with standard form. GCSE Maths', channel='Mars Maths', length='5:59',
          section='2. Calculating with Standard Form', look=''),
 ],
 9: [
     dict(id='-X0amVzMKFo', title='How to Round Numbers to Significant Figures', channel='Cognito', length='5:13',
          section='1. Rounding to a Given Accuracy', look=''),
     dict(id='JTQ2Wh5E2js', title='How to Estimate in Maths', channel='Cognito', length='4:36',
          section='2. Estimating Calculations', look='Round each number to 1 significant figure, then calculate.'),
 ],
 10: [
     dict(id='SC7cIlvnWmQ', title='IGCSE Maths - Upper and Lower Bounds - Lesson 16', channel='Mr Beling', length='5:03',
          section='1. Bounds of a Rounded Value', look=''),
     dict(id='H4L35GSdqmw', title='Upper & Lower Bounds | Number | Maths | FuseSchool', channel='FuseSchool - Global Education', length='4:31',
          section='2. Bounds of Calculations (Extended)', look='Which bounds to combine for the largest and smallest results.'),
 ],
 11: [
     dict(id='UcPVAh4igpI', title='What are Ratios & How to Simplify Them (Part 1)', channel='Cognito', length='4:58',
          section='1. Simplifying Ratios', look=''),
     dict(id='0loUi7GI-wY', title='Simplifying Harder Ratios (Decimals, Mixed Units and 1:n)', channel='Cognito', length='5:27',
          section='1. Simplifying Ratios', look='Ratios with decimals, mixed units and the form 1 : n.'),
 ],
}
