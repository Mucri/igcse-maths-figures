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

 # L12-L16 checked 5 Dec 2026 (late) in Chrome; none over 10:00.
 12: [
     dict(id='xLr0ElDc48I', title='How to find density, mass, and volume', channel='MooMooMath and Science', length='5:17',
          section='2. Other Measures of Rate: Density, Pressure and Population Density', look=''),
     dict(id='7fz-4BUDyqg', title='The Speed, Distance and Time trick', channel='Xcelerate Math', length='5:00',
          section='3. Average Speed', look=''),
 ],
 13: [
     dict(id='MTxNPBupKMo', title='Percentage Increase and Decrease (Multiplier Method)', channel='Cognito', length='7:20',
          section='2. Percentage Increase and Decrease', look=''),
     dict(id='FBCs95Co_oU', title='Compound Interest - Corbettmaths', channel='corbettmaths', length='7:24',
          section='3. Simple and Compound Interest', look=''),
     dict(id='aG5zkrCiQpM', title='Reverse Percentages - Corbettmaths', channel='corbettmaths', length='6:54',
          section='4. Reverse Percentages (Extended)', look=''),
 ],
 14: [
     dict(id='_0Qgh9eKKwA', title='10 Calculator Tricks YOU NEED Before your Maths Exam', channel='Brainstorm - Maths and Science', length='8:32',
          section='1. Using a Calculator Efficiently', look='Check the keys on your own calculator model as you watch.'),
 ],
 15: [
     dict(id='SZv_a0fjDfE', title='How to Read Timetables', channel='EasyTeaching', length='8:20',
          section='2. Timetables and Time Zones', look="A gentle start; the lesson's examples go further."),
     dict(id='3ZopQfmTISw', title='Exchange Rates', channel='corbettmaths', length='5:46',
          section='3. Calculating with Money', look=''),
 ],
 16: [
     dict(id='ElYCe9rpSsw', title='Exponential Growth and Decay Explained in 5 Mins', channel='The Practice Book', length='4:26',
          section='1. Linear and Exponential Growth', look=''),
     dict(id='oST-qv5TEdE', title='The Maths Prof: Exponential Growth & Decay IGCSE GCSE Exam Questions', channel='The Maths Prof', length='8:02',
          section='2. Exponential Decay and Depreciation', look='Exam-style questions worked through.'),
 ],
 # L32 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 32: [
     dict(id='VM3i6-gvKSA', title='GCSE Maths - How to Plot a Straight Line Using a Table of Coordinates', channel='Cognito', length='6:44',
          section='1. Using a Table of Values', look=''),
     dict(id='nUk47WSiS30', title='GCSE Maths - What on Earth is y = mx + c', channel='Cognito', length='4:53',
          section='2. The Gradient-Intercept Method: y = mx + c', look='What m and c tell you about a line.'),
     dict(id='mhO_ANLBKXo', title='GCSE Maths - Plotting a Line by Finding Where it Crosses the Axes', channel='Cognito', length='3:47',
          section='3. Lines in Other Forms', look='The cover-up method for equations like 3x + 2y = 6.'),
 ],
 # L17 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 17: [
     dict(id='wzAotwNPhm8', title='GCSE Maths - What on Earth are Surds??? And How do You Simplify Them? (Part 1/3)', channel='Cognito', length='5:37',
          section='1. What Is a Surd? Simplifying Surds', look=''),
     dict(id='ApPCgZWxzro', title='GCSE Maths - Surd Rules and Simplifying Expressions Containing Surds (Part 2/3)', channel='Cognito', length='7:50',
          section='2. Calculating with Surds', look=''),
     dict(id='-5Z0xfYr0yE', title='GCSE Maths - How to Rationalise the Denominator of a Surd (Part 3/3)', channel='Cognito', length='5:27',
          section='3. Rationalising the Denominator', look=''),
 ],
 # L18 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 18: [
     dict(id='QvxWrYtzrtM', title='GCSE Maths - Expressions vs Equations', channel='Cognito', length='2:02',
          section='1. Letters as Generalised Numbers', look='The difference between an expression, an equation and a formula.'),
     dict(id='ZkC2FX5TOJ8', title='Substitution into Expressions', channel='corbettmaths', length='3:33',
          section='2. Substituting into Expressions', look=''),
     dict(id='t8Z9SUFcAR4', title='Substitution into formula: GCSE maths revision tutor', channel='Oxford Mathematics Education - Yarm', length='3:34',
          section='3. Substituting into Formulas', look=''),
 ],
 # L19 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 19: [
     dict(id='g9VIuFYB98g', title='GCSE Maths - How to Simplify Expressions by Collecting Like Terms', channel='Cognito', length='4:41',
          section='1. Simplifying by Collecting Like Terms', look=''),
     dict(id='Dvo1Q-yBBhk', title='GCSE Maths - How to Expand Double Brackets', channel='Cognito', length='4:40',
          section='2. Expanding Brackets', look=''),
     dict(id='3kE_Q-JdlO4', title='GCSE Maths - Factorising Quadratics - Part 1 (When the x² Coefficient is 1)', channel='Cognito', length='6:23',
          section='4. Factorising Quadratics and Completing the Square [Extended]', look=''),
 ],
 # L20 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 20: [
     dict(id='nmINoGS5A5M', title='The Maths Prof: Simplifying Algebraic Fractions', channel='The Maths Prof', length='8:47',
          section='1. Simplifying Algebraic Fractions', look=''),
     dict(id='c89f9IewdkI', title='Dividing Algebraic Fractions', channel='corbettmaths', length='5:32',
          section='2. Multiplying and Dividing Algebraic Fractions', look=''),
     dict(id='w3JewxYjiNs', title='Adding Algebraic Fractions', channel='corbettmaths', length='7:00',
          section='3. Adding and Subtracting Algebraic Fractions', look=''),
 ],
 # L21 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 21: [
     dict(id='tHCM6qNdVSc', title='GCSE Maths - How to Multiply and Divide Numbers With Powers (Powers Part 2/6)', channel='Cognito', length='6:33',
          section='1. The Rules of Indices with Letters', look=''),
     dict(id='DvNYkbafpIY', title='GCSE Maths - What to do when Powers are Fractions (Powers Part 6/6)', channel='Cognito', length='6:55',
          section='2. Fractional Indices with Letters (Extended)', look=''),
     dict(id='lLf9SiO7T38', title='Equations involving Indices', channel='Jacob Sichamba Online Math', length='6:10',
          section='3. Solving Equations with the Unknown in the Index', look=''),
 ],
 # L22 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 22: [
     dict(id='9FuR91H8EVU', title='GCSE Maths - How to Solve Algebraic Equations (Part 1 of 3)', channel='Cognito', length='6:12',
          section='1. Constructing and Solving Linear Equations', look=''),
     dict(id='68hMhae269k', title='GCSE Maths - How to Solve Simultaneous Equations - Using the Elimination Technique', channel='Cognito', length='8:21',
          section='2. Simultaneous Equations', look=''),
     dict(id='maejPmUzqpM', title='GCSE Maths - Solving Quadratics Using the Quadratic Formula', channel='Cognito', length='5:26',
          section='3. Quadratic Equations (Extended)', look=''),
 ],
 # L23 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 23: [
     dict(id='e_tY6X5PwWw', title='GCSE Maths - What are Inequalities? (Inequalities Part 1)', channel='Cognito', length='5:31',
          section='1. Representing and Interpreting Inequalities', look=''),
     dict(id='u-YNzmlZWeg', title='GCSE Maths - Solving Algebraic Inequalities with 1 Inequality Sign (Inequalities Part 2)', channel='Cognito', length='4:31',
          section='2. Solving Linear Inequalities', look=''),
     dict(id='aexvnpH-jhI', title='Inequalities and Regions on Graphs - Corbettmaths', channel='corbettmaths', length='5:03',
          section='3. Inequalities and Regions on a Graph', look=''),
 ],
 # L24 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 24: [
     dict(id='pLC_GqWxU2s', title='Sequences (Term-to-term Rule) - GCSE Maths', channel='1st Class Maths', length='9:32',
          section='1. Continuing Sequences and Term-to-Term Rules', look=''),
     dict(id='RAjTpz3yQ3Q', title='GCSE Maths - How to Write Expressions for the nth term of Arithmetic Sequences', channel='Cognito', length='6:14',
          section='2. The nth Term of a Linear Sequence', look=''),
     dict(id='7Isa4P8lISc', title='Finding the nth term of a Quadratic Sequence - GCSE Higher Maths', channel='1st Class Maths', length='5:43',
          section='3. Quadratic, Cubic and Exponential Sequences', look=''),
 ],
 # L25 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 25: [
     dict(id='eGKT1EFseJc', title='GCSE Maths - How to Write Algebraic Expressions for Directly Proportional Relationships', channel='Cognito', length='5:43',
          section='1. Direct Proportion', look=''),
     dict(id='OCZSFmHnNI4', title='GCSE Maths - What Does Inversely Proportional Mean?', channel='Cognito', length='4:34',
          section='2. Inverse Proportion', look=''),
 ],
 # L26 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 26: [
     dict(id='YrTfh2VChJo', title='GCSE Maths - How to Use Conversion Graphs', channel='Cognito', length='3:09',
          section='1. Conversion Graphs and Graphs from Data', look=''),
     dict(id='oxOiuqUfWKA', title='Distance Time Graphs - Corbettmaths', channel='corbettmaths', length='8:09',
          section='2. Distance&ndash;Time (Travel) Graphs', look=''),
     dict(id='SCEFAyLzGAc', title='Velocity-Time Graphs - GCSE Maths', channel="Jack's Maths", length='5:22',
          section='3. Speed&ndash;Time Graphs (Extended)', look=''),
 ],
 # L27 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 27: [
     dict(id='fV6zQwIMUx8', title='GCSE Maths - How Do You Plot A Quadratic Curve?', channel='Cognito', length='5:27',
          section='2. Quadratic Graphs and Solving Equations', look=''),
     dict(id='1xmdZ2Wqznc', title='GCSE Maths - What are Reciprocal Graphs?', channel='Cognito', length='4:42',
          section='3. Reciprocal, Cubic and Other Graphs', look=''),
     dict(id='z9ZNgByfccs', title='Exponential Graphs - GCSE Maths', channel='Brainstorm - Maths and Science', length='3:02',
          section='4. Exponential Graphs, Growth and Decay (Extended)', look=''),
 ],
 # L28 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 28: [
     dict(id='ia51_eXDAQ0', title='GCSE Maths - What are Quadratic Graphs?', channel='Cognito', length='2:47',
          section='2. Sketching Quadratics', look=''),
     dict(id='nTQDu_r8mjA', title='How to sketch quadratic graphs (by completing the square)', channel='64 maths', length='9:00',
          section='2. Sketching Quadratics', look='Finding the turning point by completing the square.'),
     dict(id='wCA1VskgTag', title='GCSE Maths - What are Cubic Graphs & How to Plot Them', channel='Cognito', length='4:50',
          section='3. Sketching Cubics (Extended)', look=''),
 ],
 # L29 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 29: [
     dict(id='XWGlr-wtnf8', title='Differentiation (Power Rule)', channel='1st Class Maths', length='9:00',
          section='2. Differentiating axⁿ', look=''),
     dict(id='1Jx0D8HBQ9s', title='IGCSE Maths Differentiation: Stationary Points', channel='Bun P Tutoring', length='7:09',
          section='3. Stationary Points', look=''),
     dict(id='y9M6kmgSnw8', title='Differentiation (Maxima and Minima)', channel='1st Class Maths', length='9:23',
          section='4. Maximum or Minimum?', look=''),
 ],
 # L30 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 30: [
     dict(id='ZRQJGecu1fs', title='Function Notation - GCSE Higher Maths', channel='1st Class Maths', length='4:56',
          section='1. Functions and Function Notation', look=''),
     dict(id='zpF9nbjResY', title='Inverse Functions - Corbettmaths', channel='corbettmaths', length='5:37',
          section='3. Inverse Functions', look=''),
     dict(id='lSRehCwoxs8', title='Composite Functions - GCSE Higher Maths', channel='1st Class Maths', length='5:15',
          section='4. Composite Functions', look=''),
 ],
 # L31 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 31: [
     dict(id='8h5oiIEVDRY', title='Introduction to Coordinate Plane: X-axis, Y-axis, Origin, Coordinates or Ordered pairs, Quadrants', channel='GoTutor Math', length='3:32',
          section='1. The Cartesian Plane', look=''),
     dict(id='5oGFVc7Dbn8', title='How to Plot Points on a Coordinate Plane (All 4 Quadrants)', channel='GoTutor Math', length='4:30',
          section='2. Reading and Plotting Points', look=''),
 ],
 # L33 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 33: [
     dict(id='X7D6b_kxqZE', title='Finding The Gradient Of A Straight Line - FuseSchool', channel='FuseSchool - Global Education', length='4:21',
          section='1. What the Gradient Measures', look=''),
     dict(id='zVSq5b3PPfY', title='GCSE Maths - How to Find the Gradient of a Straight Line', channel='Cognito', length='6:48',
          section='2. Finding the Gradient from a Grid', look=''),
     dict(id='T0g6M0YlXvk', title='GCSE Maths - How to Find the Gradient Using the Coordinates of Two Points', channel='Cognito', length='4:50',
          section='3. Gradient from Two Points (Extended)', look=''),
 ],
 # L34 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 34: [
     dict(id='q8Qm0Xbqre4', title='Distance between two coordinates - Corbettmaths', channel='corbettmaths', length='5:07',
          section='1. The Length of a Line Segment', look=''),
     dict(id='MpJUxVl_Egw', title='GCSE Maths - How to Find the Midpoint of a Line', channel='Cognito', length='4:39',
          section='3. The Midpoint of a Line Segment', look=''),
     dict(id='OXas5RjLLYk', title='Given the midpoint and coordinates of point A, to find the coordinates of point B', channel='Jacob Sichamba Online Math', length='2:45',
          section='4. Problems Using Length and Midpoint', look=''),
 ],
 # L35 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 35: [
     dict(id='ys0Dxj-jKTk', title='GCSE Maths - How to Find the Equation of a Straight Line (y = mx + c)', channel='Cognito', length='4:28',
          section='2. The Equation from a Graph', look=''),
     dict(id='ZJOezY0xfr0', title='Equation of a Line Through a Point - Corbettmaths', channel='corbettmaths', length='8:13',
          section='3. The Equation from a Point and a Gradient, or Two Points', look=''),
     dict(id='UdHaBsfatxc', title='GCSE Maths - Finding the Equation of a Straight Line From 2 Sets of Coordinates', channel='Cognito', length='6:07',
          section='3. The Equation from a Point and a Gradient, or Two Points', look=''),
 ],
 # L36 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 36: [
     dict(id='0SD0z2VMS7M', title='GCSE Maths - Parallel Lines', channel='Cognito', length='5:04',
          section='2. The Equation of a Parallel Line Through a Point', look=''),
     dict(id='DWyaGrTA884', title='Linear graphs and parallel lines - Corbettmaths', channel='corbettmaths', length='5:16',
          section='1. Parallel Lines Have Equal Gradients', look=''),
 ],
 # L37 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 37: [
     dict(id='tXxIwT6ZSwQ', title='GCSE Maths - Perpendicular Lines', channel='Cognito', length='5:20',
          section='1. Perpendicular Gradients', look=''),
     dict(id='PrwhdgnLK5k', title='Perpendicular graphs - Corbettmaths', channel='corbettmaths', length='8:03',
          section='2. The Equation of a Perpendicular Line', look=''),
 ],
 # L38 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 38: [
     dict(id='mlG56WCfobI', title='GCSE Maths - Types of Quadrilateral', channel='Cognito', length='6:00',
          section='2. Triangles and Quadrilaterals', look=''),
     dict(id='lEijwy3lrZ8', title='GCSE Maths - The Eight 3D Shapes You Need to Know - Vertices, Edges and Faces', channel='Cognito', length='3:29',
          section='3. Polygons, Solids and Nets', look=''),
     dict(id='FcOU6DF876M', title='Parts of the Circle - Corbettmaths', channel='corbettmaths', length='2:49',
          section='4. The Vocabulary of a Circle', look=''),
 ],
 # L39 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 39: [
     dict(id='N8TGOMH5Y50', title='How to Use a Protractor to Measure an Angle', channel='Math with Mr. J', length='4:59',
          section='1. Measuring and Drawing Lines and Angles', look=''),
     dict(id='o13HKzmYSUA', title='Constructing sss triangles - Corbettmaths', channel='corbettmaths', length='3:08',
          section='2. Constructing a Triangle from Three Sides', look=''),
     dict(id='cnySNeoPx50', title='Nets - Corbettmaths', channel='corbettmaths', length='9:49',
          section='3. Nets of Solids', look=''),
 ],
 # L40 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 40: [
     dict(id='6XpBX-7cDPE', title='GCSE Maths - Using Scales on Maps and Scale Diagrams', channel='Cognito', length='8:45',
          section='1. Scales and Scale Drawings', look=''),
     dict(id='2PZ41oDEZ_Q', title='Maps and Scales - Corbettmaths', channel='corbettmaths', length='5:50',
          section='2. Maps', look=''),
     dict(id='pm8i-thxvCo', title='GCSE Maths - What are Bearings?', channel='Cognito', length='5:28',
          section='3. Three-Figure Bearings', look=''),
 ],
 # L41 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 41: [
     dict(id='8-4KQw8unfY', title='GCSE Maths - Similar Shapes', channel='Cognito', length='5:19',
          section='1. Similar Shapes and the Scale Factor', look=''),
     dict(id='GlD88EpEJVo', title='Similar Shapes: Areas', channel='corbettmaths', length='8:59',
          section='3. Areas and Volumes of Similar Shapes (Extended)', look=''),
     dict(id='2ZS3z4mksyw', title='Similar Shapes Length, Area and Volume', channel='Maths Genie', length='6:14',
          section='3. Areas and Volumes of Similar Shapes (Extended)', look=''),
 ],
 # L42 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 42: [
     dict(id='rNURPkUEvg0', title='Line Symmetry - Corbettmaths', channel='corbettmaths', length='5:46',
          section='1. Line Symmetry', look=''),
     dict(id='YUCUcFBuFbU', title='Rotational Symmetry - Corbettmaths', channel='corbettmaths', length='6:53',
          section='2. Rotational Symmetry', look=''),
     dict(id='lE3ORTCRwlA', title='Planes of Symmetry in 3D Shapes - GCSE Maths - Mr Mathematics', channel='Jonathan Robinson', length='3:41',
          section='4. Symmetry of Solids (Extended)', look=''),
 ],
 # L43 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 43: [
     dict(id='QEsjIeSnEHU', title='Angles in a Triangle', channel='corbettmaths', length='4:33',
          section='2. Angles in Triangles and Quadrilaterals', look=''),
     dict(id='I5auyoXYoX0', title='GCSE Maths - Alternate, Corresponding and Allied Angles - Parallel Lines Angle Rules', channel='Cognito', length='5:35',
          section='3. Angles and Parallel Lines', look=''),
     dict(id='gVo8ZrtlSp0', title='Angles in Polygons - Corbettmaths', channel='corbettmaths', length='9:35',
          section='4. Angles in Polygons', look=''),
 ],
 # L44 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 44: [
     dict(id='vgMSLsos7Ew', title='Circle Theorems - Corbettmaths', channel='corbettmaths', length='3:45',
          section='1. The Angle in a Semicircle', look=''),
     dict(id='rjioK-3ehPw', title='Circle theorems - tangent and radius meet at 90 degrees', channel='GraphicMaths', length='4:16',
          section='2. Tangent and Radius', look=''),
     dict(id='LpUa3fwXl0U', title='Circle Theorems for IGCSE/GCSE Maths Explained (with examples)', channel='Save My Exams', length='9:53',
          section='4. Cyclic Quadrilaterals and the Alternate Segment Theorem (Extended)', look=''),
 ],
 # L45 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 45: [
     dict(id='IVsJ_1Kz8NI', title='CIRCLE THEOREM - Perpendicular bisector of chord', channel='Amazing Maths', length='3:45',
          section='2. The Perpendicular Bisector of a Chord', look=''),
     dict(id='c-dssgzIuBk', title='Circle Theorems: Using Tangents From A Point To A Circle (Grade 6) - OnMaths GCSE Maths Revision', channel='onmaths', length='3:05',
          section='3. Tangents from an External Point', look=''),
     dict(id='XUus6-9E9sQ', title='Everything About Circle Theorems - In 3 minutes!', channel='EasiAsPi', length='4:11',
          section='4. Problems Using Several Circle Properties', look=''),
 ],
 # L46 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 46: [
     dict(id='1az6Gjb2wtk', title='Converting Metric Units for Length', channel='corbettmaths', length='6:58',
          section='1. Length, Mass and Capacity', look=''),
     dict(id='nv26rIqbc4g', title='Converting Metric Units of Area', channel='corbettmaths', length='4:23',
          section='2. Units of Area', look=''),
     dict(id='7xAGhkI1ePk', title='Converting Metric Units of Volume', channel='corbettmaths', length='2:47',
          section='3. Units of Volume', look=''),
 ],
 # L47 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 47: [
     dict(id='6UCVcYnjBG4', title='Perimeter - Corbettmaths', channel='corbettmaths', length='6:25',
          section='1. Perimeter', look=''),
     dict(id='uj6k22WubCk', title='Area of Parallelograms - How to Find the Area of a Parallelogram', channel='Math with Mr. J', length='4:30',
          section='3. Area of Parallelograms and Trapeziums', look=''),
     dict(id='jWX9KNToIcA', title='Area of a Trapezium - Corbettmaths', channel='corbettmaths', length='3:50',
          section='3. Area of Parallelograms and Trapeziums', look=''),
 ],
 # L48 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 48: [
     dict(id='X3ZyTM78ygk', title='GCSE Maths - How to find the Area and Circumference of a Circle (Circles Part 1)', channel='Cognito', length='5:12',
          section='1. Circumference of a Circle', look=''),
     dict(id='Of8p1SfOcR0', title='Area of a Circle - Corbettmaths', channel='corbettmaths', length='4:18',
          section='2. Area of a Circle', look=''),
     dict(id='jmFw7xZNZ_I', title='Area of a Sector - Corbettmaths', channel='corbettmaths', length='8:09',
          section='3. Arc Length and Sector Area', look=''),
 ],
 # L49 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 49: [
     dict(id='_QdIzOVcjNI', title='How to Find the Volume of Cylinders & Prisms', channel='Cognito', length='3:28',
          section='1. Cuboids and Prisms', look=''),
     dict(id='n0t3x-I5d5A', title='Surface Area of a Cylinder - Corbettmaths', channel='corbettmaths', length='4:25',
          section='2. Cylinders', look=''),
     dict(id='e_jqJtObKfI', title='GCSE Maths - How to find the Volumes of Cones and Pyramids', channel='Cognito', length='2:30',
          section='3. Pyramids and Cones', look=''),
 ],
 # L50 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 50: [
     dict(id='EoMPwuBBYq8', title='GCSE Maths - How to find the Area of Compound Shapes', channel='Cognito', length='4:36',
          section='1. Compound Shapes: Area and Perimeter', look=''),
     dict(id='3WTGjeOi9ks', title='Area of a Quarter Circle - Corbettmaths', channel='corbettmaths', length='5:22',
          section='2. Parts of Shapes', look=''),
     dict(id='j06P-oKn094', title='How to Find the Volume of a Frustum', channel='Cognito', length='3:51',
          section='4. Parts of Solids: Hemispheres and Frustums', look=''),
 ],
 # L51 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 51: [
     dict(id='CnHgqfBSgco', title="GCSE Maths - Pythagoras' Theorem And How To Use It", channel='Cognito', length='6:31',
          section="1. Pythagoras' Theorem: Finding the Hypotenuse", look=''),
     dict(id='7mbN6HntdkE', title='Pythagoras - Rectangles and Isosceles Triangles', channel='corbettmaths', length='6:29',
          section='3. Solving Problems', look=''),
     dict(id='ilB39N6WGR0', title='Use Pythagoras to decide if a triangle is right-angled', channel='Toddie', length='4:02',
          section='4. Is the Triangle Right-angled? Exact Answers', look=''),
 ],
 # L52 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 52: [
     dict(id='WFH_7n7hpHo', title='Trigonometry - SOH CAH TOA - Sin, Cos, Tan', channel='Cognito', length='8:14',
          section='1. Sine, Cosine and Tangent', look=''),
     dict(id='xWpaOmk5k74', title='Trigonometry missing angles - Corbettmaths', channel='corbettmaths', length='7:56',
          section='3. Finding a Missing Angle and Using Bearings', look=''),
     dict(id='Sja5rEqmpa4', title='Angles Of Elevation & Depression - Trigonometry - Maths - FuseSchool', channel='FuseSchool - Global Education', length='2:35',
          section='4. Elevation, Depression and Shortest Distance (Extended)', look=''),
 ],
 # L53 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 53: [
     dict(id='UjgOR07zOzY', title='Exact trigonometric values - Corbettmaths', channel='corbettmaths', length='5:03',
          section='2. The Table of Exact Values', look=''),
     dict(id='PF2nmCVSUEs', title='Exact Trig Values - Hand Trick - Trigonometry - Maths - FuseSchool', channel='FuseSchool - Global Education', length='4:07',
          section='2. The Table of Exact Values', look=''),
 ],
 # L54 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 54: [
     dict(id='g9iKAGKIqa8', title='Sine Graph - GCSE Further Maths - Corbettmaths', channel='corbettmaths', length='7:00',
          section='1. The Graphs of y = sin x and y = cos x', look=''),
     dict(id='bRy04OtzCSw', title='Tangent Graph - GCSE Further Maths - Corbettmaths', channel='corbettmaths', length='6:50',
          section='2. The Graph of y = tan x', look=''),
     dict(id='2usVyTSYDyw', title='Solving simple trig equations', channel='Brandon Grasley', length='6:27',
          section='3. Solving sin x = k and cos x = k', look=''),
 ],
 # L55 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 55: [
     dict(id='An_kU2n_3RY', title='Sine Rule missing sides - Corbettmaths', channel='corbettmaths', length='2:48',
          section='1. The Sine Rule', look=''),
     dict(id='3H3u92WJAjw', title='Cosine rule - Corbettmaths', channel='corbettmaths', length='5:07',
          section='2. The Cosine Rule', look=''),
     dict(id='S1oDtGHC2iA', title='Ambiguous Case Law of Sines', channel="Mario's Math Tutoring", length='5:12',
          section='4. The Ambiguous Case', look=''),
 ],
 # L56 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 56: [
     dict(id='Fk0Z-ArGMxE', title='3D Pythagoras - Corbettmaths', channel='corbettmaths', length='9:13',
          section='1. Lengths in a Cuboid', look=''),
     dict(id='wtpwM2y86So', title='Finding the Angle between a Line and a Plane', channel='ExamSolutions', length='6:47',
          section='2. The Angle Between a Line and a Plane', look=''),
     dict(id='JJMZJFWMrpM', title='3D Trigonometry', channel='corbettmaths', length='6:27',
          section='3. Pyramids', look=''),
 ],
 # L57 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 57: [
     dict(id='XXjkIY-WdyY', title='Describing Transformations - Reflections, Rotations, Translations and Enlargements', channel='Addvance Maths', length='7:17',
          section='1. Reflection', look=''),
     dict(id='ryXKj9W_m14', title='Rotations GCSE / IGCSE Maths - Transformations Explained Step-by-Step', channel='Save My Exams', length='5:17',
          section='2. Rotation', look=''),
     dict(id='YvpJN-h3bu0', title='Enlargements with Negative Scale Factors - Corbettmaths', channel='corbettmaths', length='5:12',
          section='3. Enlargement', look=''),
 ],
 # L58 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 58: [
     dict(id='h02d922Q5wk', title='Column Vectors - Corbettmaths', channel='corbettmaths', length='8:18',
          section='1. Writing Vectors', look=''),
     dict(id='ELF82elCfwU', title='Addition and Subtraction of Column Vectors', channel='Jonathan Robinson', length='5:54',
          section='2. Adding and Subtracting Vectors', look=''),
     dict(id='nbFEKrhpsXg', title='How to multiply vectors by a scalar', channel='Gert Jan van der Marel', length='2:11',
          section='3. Multiplying by a Scalar', look=''),
 ],
 # L59 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 59: [
     dict(id='KNCcRlJNqKY', title='How to: Find the Magnitude of a Vector', channel='Mr Wright IGCSE Maths', length='3:29',
          section='1. The Magnitude Formula', look=''),
     dict(id='mGcZGiUn39k', title='Magnitude of a Vector', channel="Mario's Math Tutoring", length='2:00',
          section='2. The Length of a Line Segment', look=''),
 ],
 # L60 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 60: [
     dict(id='E9ctEdSmqIE', title='Parallel Vectors and Collinearity', channel='Shifting Grades Online School', length='4:25',
          section='3. Parallel Vectors and Collinear Points', look=''),
     dict(id='E_sA9kcUh4o', title='Ratios in Vectors', channel='Jacob Sichamba Online Math', length='4:05',
          section='4. Ratio and Similarity Problems', look=''),
     dict(id='Rpl9fhdDUmQ', title='Vectors: Finding a Ratio Constant', channel='The Online Maths Tutor', length='6:19',
          section='4. Ratio and Similarity Problems', look=''),
 ],
 # L61 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 61: [
     dict(id='YTWM4aOqVwM', title='Probability: The Basics Explained with Examples', channel='Ace Tutors', length='4:00',
          section='2. Probability of a Single Event', look=''),
     dict(id='-RevYzm2PNk', title='The Probability Scale', channel='Maths Genie', length='3:08',
          section='1. The Probability Scale', look=''),
     dict(id='_OJNHmGiYP8', title='Venn Diagrams: Calculating Probabilities including intersections, unions and complements', channel='Joel Speranza Math', length='6:41',
          section='4. Using a Venn Diagram', look=''),
 ],
 # L62 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 62: [
     dict(id='MS6lnCTgTSw', title='Relative Frequency - Corbettmaths', channel='corbettmaths', length='7:54',
          section='1. Relative Frequency', look=''),
     dict(id='XUluwstX4gI', title='Relative Frequency - GCSE Maths', channel='GCSE Maths Rocket', length='4:28',
          section='2. Fair, Biased and Random', look=''),
     dict(id='qFvNUc1vj24', title='How to Calculate Expected Frequency (With Examples)', channel='Mr. McLean Math', length='4:24',
          section='3. Expected Frequency', look=''),
 ],
 # L63 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 63: [
     dict(id='Xqno7W0OUtE', title='Sample Space Diagrams - Corbettmaths', channel='corbettmaths', length='4:14',
          section='1. Sample Space Diagrams', look=''),
     dict(id='kNOrDWm15bY', title='Tree Diagrams - Corbettmaths', channel='corbettmaths', length='7:45',
          section='3. Tree Diagrams With Replacement', look=''),
     dict(id='wDp8Uh69nrk', title='Tree Diagrams without Replacement', channel='F Hughes', length='3:57',
          section='4. Without Replacement (Extended)', look=''),
 ],
 # L64 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 64: [
     dict(id='xhFDlmQUAZo', title='Conditional Probability - Corbettmaths', channel='corbettmaths', length='9:10',
          section='1. Conditional Probability From a Venn Diagram', look=''),
     dict(id='-bijcTgRVBQ', title='Two way tables and conditional probability', channel='Joel Speranza Math', length='5:55',
          section='2. Conditional Probability From a Table', look=''),
     dict(id='FcKAC9SGbK0', title='Probability Tree Diagrams: removing items without replacement', channel='Oxford Mathematics Education', length='3:19',
          section='3. Conditional Probability From a Tree Diagram', look=''),
 ],
 # L65 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 65: [
     dict(id='U785Y-QI-K8', title='Two Way Tables - Corbettmaths', channel='corbettmaths', length='3:42',
          section='2. Two-Way Tables', look=''),
     dict(id='fKk4fUoMssE', title='Comparing data with mean, median and range', channel='Maths Doctor', length='3:01',
          section='3. Reading and Comparing Data', look=''),
     dict(id='E91bGT9BjYk', title='How to spot a misleading graph - Lea Gaslowitz', channel='TED-Ed', length='4:10',
          section='4. Limits on Conclusions', look=''),
 ],
 # L66 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 66: [
     dict(id='zGbCFis_XpI', title='Means from Frequency Tables - Corbettmaths', channel='corbettmaths', length='3:29',
          section='2. Averages From a Frequency Table', look=''),
     dict(id='WYJBdAPyFmg', title='Quartiles from a List - Corbettmaths', channel='corbettmaths', length='9:41',
          section='3. Quartiles and Interquartile Range (Extended)', look=''),
     dict(id='KwpcKCX51ro', title='Estimated Means from Grouped Data - Corbettmaths', channel='corbettmaths', length='4:10',
          section='4. Grouped Data (Extended)', look=''),
 ],
 # L67 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 67: [
     dict(id='EWUHQ4sXD1I', title='Composite Bar Charts - Corbettmaths', channel='corbettmaths', length='5:58',
          section='1. Bar Charts', look=''),
     dict(id='omOjbDcEVhI', title='Drawing Pie Charts - Corbettmaths', channel='corbettmaths', length='3:41',
          section='2. Pie Charts', look=''),
     dict(id='j9PL-nrE6iM', title='Drawing Stem and Leaf Diagrams - Corbettmaths', channel='corbettmaths', length='6:01',
          section='4. Stem-and-Leaf Diagrams and Frequency Distributions', look=''),
 ],
 # L68 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 68: [
     dict(id='VUaOCgJTPjI', title='Scatter Graphs - Corbettmaths', channel='corbettmaths', length='7:47',
          section='1. Drawing a Scatter Diagram', look=''),
     dict(id='hlGrp8X3XyY', title='Scatter Graphs Correlation - Corbettmaths', channel='corbettmaths', length='2:03',
          section='2. Correlation', look=''),
     dict(id='6Oyc61dlnTI', title='How to draw a line of best fit (and avoid the most common mistakes)', channel='Mr Doey', length='4:40',
          section='3. The Line of Best Fit', look=''),
 ],
 # L69 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 69: [
     dict(id='FCnqp-Z9FC4', title='Drawing Cumulative Frequency Graphs - Corbettmaths', channel='corbettmaths', length='4:47',
          section='2. Drawing the Diagram', look=''),
     dict(id='DwM6MrGq1h4', title='Reading Cumulative Frequency Graphs - Corbettmaths', channel='corbettmaths', length='4:11',
          section='3. Median, Quartiles and IQR', look=''),
 ],
 # L70 checked 6 Dec 2026 in Chrome (lengthSeconds, playableInEmbed true, status OK).
 70: [
     dict(id='wGzp-wM90EU', title='Drawing Histograms - Corbettmaths', channel='corbettmaths', length='4:42',
          section='2. Drawing a Histogram', look=''),
     dict(id='vhcikRsrdJo', title='Histogram Finding Frequency - Corbettmaths', channel='corbettmaths', length='2:23',
          section='3. Reading Frequencies From a Histogram', look=''),
 ],
}
