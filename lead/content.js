// Leader Lab content. All numbers in examples are illustrative teaching numbers, not real company data.
// Swap in your own company's figures when you practise.

window.MODULES = [
  { id: "shift", name: "From people leader to business leader", icon: "🧭" },
  { id: "econ", name: "Support economics", icon: "₹" },
  { id: "value", name: "From CSAT to revenue", icon: "📈" },
  { id: "pnl", name: "P&L basics", icon: "📊" },
  { id: "case", name: "Business cases and ROI", icon: "🧮" },
  { id: "strategy", name: "Strategic thinking", icon: "♟️" },
  { id: "exec", name: "Executive communication", icon: "📝" },
  { id: "influence", name: "Stakeholders and influence", icon: "🤝" },
  { id: "presence", name: "Voice in the room", icon: "🎤" }
];

window.LESSONS = [
  // ---------- shift ----------
  { id: "shift1", m: "shift", t: "Two scorecards",
    body: [
      "A people leader is judged on the health of the team: engagement, growth, attrition, quality. A business leader is judged on what the company pays for: <b>revenue kept or grown, cost, risk and speed</b>.",
      "The feedback \"excellent people leader, not yet a business leader\" is not asking you to do less for your people. It asks you to carry a second scorecard and talk about it as often as the first.",
      "The quickest change: every time you share a team result, add the business result it produced."
    ],
    ex: "People scorecard: \"Attrition is down to 9% and CSAT is 92%.\"<br>Business scorecard: \"Lower attrition saved about ₹40 lakh in hiring and ramp-up, and better CSAT is protecting our renewal base.\"",
    q: { q: "Which line sounds most like a business leader?", opts: [
      "My team worked really hard this quarter and morale is high.",
      "We cut repeat contacts by 18%, which frees about ₹30 lakh a year we can put into the enterprise tier.",
      "We closed 1,20,000 tickets this quarter, a new record."
    ], a: 1, why: "It links an ops result to money and to a choice the business can make. Volume and effort are activity, not outcome." },
    act: "In the Journal, write the three business outcomes your function most affects (for example retention, cost to serve, product quality)." },

  { id: "shift2", m: "shift", t: "Own a number the CEO cares about",
    body: [
      "Business leaders are known for a number. Pick one or two metrics that sit on the company's own goals, such as net revenue retention, cost to serve, or gross margin, and become the person who knows them cold.",
      "For each one know four things: <b>today's value, the trend, the target, and the two or three drivers you control</b>.",
      "When you speak, start from that number. It gives you a reason to speak and a point to make."
    ],
    ex: "\"Cost to serve per active customer is ₹1,450 a year, down from ₹1,700. Our target is ₹1,300. The two drivers are contact rate and the share of contacts solved by self-service.\"",
    q: { q: "You can only bring one metric to the leadership team. Which is best?", opts: [
      "Average handle time",
      "Number of agents trained this month",
      "Cost to serve per customer, with its trend and target"
    ], a: 2, why: "Handle time and training are inputs. Cost to serve is the outcome finance and the CEO track, and it contains the inputs." },
    act: "Find your company's top three goals for this year and write, for each, how support moves it." },

  { id: "shift3", m: "shift", t: "Bring a point of view, not an update",
    body: [
      "Updates tell people what happened. A point of view tells them what to do next. Leadership teams remember the second.",
      "A simple shape: <b>\"I recommend X, because Y. It costs Z. The main risk is W, and here is how we handle it.\"</b>",
      "You say you speak only when you have a point to make. That is a strength. The job is to arrive with points already prepared, so you have something to say every time."
    ],
    ex: "Update: \"Chat volume grew 30%.\"<br>Point of view: \"I recommend we move billing questions to self-service, because they are 25% of chat and mostly the same five answers. It costs one sprint of web work and saves about 3,000 contacts a month.\"",
    q: { q: "What turns an update into a point of view?", opts: [
      "More detail and more charts",
      "A clear recommendation with the reason, cost and risk",
      "Saying it with more confidence"
    ], a: 1, why: "Confidence helps, but the recommendation is what makes it a business contribution." },
    act: "Before your next leadership meeting, write one recommendation in the I recommend / because / costs / risk shape." },

  // ---------- econ ----------
  { id: "econ1", m: "econ", t: "Cost per contact and cost to serve",
    body: [
      "<b>Cost per contact = total support cost ÷ number of contacts.</b> Total cost means everything: salaries, benefits, BPO fees, tools and licences, telephony, facilities and management overhead.",
      "Cost per <i>resolution</i> is better, because a contact that comes back twice really cost three times.",
      "<b>Cost to serve</b> = total support cost ÷ active customers. It is the number finance cares about, because it scales with the business."
    ],
    ex: "Example numbers: ₹1.2 crore a month of support cost ÷ 60,000 contacts = <b>₹200 per contact</b>. If 15% of contacts are repeats, cost per resolution is ₹1.2 crore ÷ 51,000 ≈ ₹235.",
    q: { q: "Support costs ₹75 lakh a month and handles 50,000 contacts. What is the cost per contact?", opts: ["₹100", "₹150", "₹1,500"], a: 1, why: "₹75,00,000 ÷ 50,000 = ₹150." },
    act: "Ask your finance partner for last quarter's fully loaded support cost and work out your real cost per contact." },

  { id: "econ2", m: "econ", t: "Contact rate: the cheapest contact is the one that never happens",
    body: [
      "<b>Contact rate = contacts ÷ customers (or orders, or active users).</b> It shows whether demand grows faster than the business.",
      "Handling contacts faster saves minutes. Removing the reason for the contact saves the whole cost, and it makes customers happier.",
      "Rank your contact drivers by volume. The top three usually make up a big share. Each one has an owner outside support: product, billing, logistics. Bring them the number."
    ],
    ex: "Example numbers: 1,00,000 orders and 8,000 contacts = 8% contact rate. \"Where is my order\" is 30% of them (2,400). Fixing half of those with proactive tracking messages saves 1,200 contacts × ₹200 = <b>₹2.4 lakh a month</b>.",
    q: { q: "Which usually saves the most money?", opts: [
      "Cutting handle time by 30 seconds",
      "Removing the top contact driver at its source",
      "Adding a new QA form"
    ], a: 1, why: "Removing demand saves the full cost of every avoided contact, not just a slice of time." },
    act: "List your top five contact drivers with their share of volume and the team that owns the root cause." },

  { id: "econ3", m: "econ", t: "Capacity math in two lines",
    body: [
      "<b>Workload hours = contacts × handle time.</b>",
      "<b>Productive hours per agent = paid hours × (1 − shrinkage) × occupancy.</b> Shrinkage is leave, training, meetings and breaks. Occupancy is the share of logged-in time spent on contacts.",
      "<b>Agents needed = workload hours ÷ productive hours per agent.</b> Being fluent in this lets you answer \"why do you need more people?\" in one sentence."
    ],
    ex: "Example numbers: 60,000 contacts × 8 minutes = 8,000 hours. Each agent: 160 paid hours × 0.70 × 0.85 = 95.2 productive hours. 8,000 ÷ 95.2 ≈ 84, so <b>about 85 agents</b>.",
    q: { q: "Workload is 4,750 hours a month and each agent gives 95 productive hours. How many agents?", opts: ["about 45", "about 50", "about 60"], a: 1, why: "4,750 ÷ 95 = 50." },
    act: "Run your own numbers in the Capacity calculator (Tools tab)." },

  { id: "econ4", m: "econ", t: "Automation value, honestly counted",
    body: [
      "Bots, self-service and AI are judged on <b>net contacts avoided × cost per contact − what the tool costs</b>.",
      "Watch for deflection that isn't: a customer who leaves the bot and calls anyway was not deflected. Count recontacts within a few days.",
      "Finance trusts leaders who count conservatively. Under-promise, then show the actuals."
    ],
    ex: "Example numbers: the bot \"resolves\" 5,000 chats a month, but 20% come back within 3 days, so 4,000 are truly avoided. 4,000 × ₹200 = ₹8 lakh. The bot costs ₹3 lakh a month, so the <b>net saving is ₹5 lakh a month</b>.",
    q: { q: "A bot closes 10,000 chats, 30% recontact, cost per contact is ₹150, and the bot costs ₹4 lakh a month. Net monthly saving?", opts: ["₹6.5 lakh", "₹11 lakh", "₹15 lakh"], a: 0, why: "7,000 real deflections × ₹150 = ₹10.5 lakh, minus ₹4 lakh = ₹6.5 lakh." },
    act: "Check how your current self-service tools measure deflection. Do they count recontacts?" },

  // ---------- value ----------
  { id: "value1", m: "value", t: "Retention is where the money is",
    body: [
      "<b>Churn</b> is the share of customers (or revenue) lost in a period. <b>Net revenue retention</b> is revenue this year from last year's customers ÷ their revenue last year; above 100% means they grew.",
      "<b>Customer lifetime ≈ 1 ÷ annual churn.</b> <b>Lifetime value ≈ yearly revenue per customer × gross margin × lifetime.</b>",
      "Support touches retention more than almost any other team. Saying it in rupees is what makes the leadership team listen."
    ],
    ex: "Example numbers: 2,000 customers paying ₹6 lakh a year, 12% annual churn. 240 customers leave = ₹14.4 crore of revenue a year. Cutting churn by one point keeps 20 customers = <b>₹1.2 crore a year</b>.",
    q: { q: "1,000 customers at ₹5 lakh a year. Churn falls from 10% to 9%. Revenue kept per year?", opts: ["₹5 lakh", "₹50 lakh", "₹5 crore"], a: 1, why: "1 point of 1,000 = 10 customers × ₹5 lakh = ₹50 lakh." },
    act: "Ask for your company's churn and average revenue per customer, then work out what one point of churn is worth." },

  { id: "value2", m: "value", t: "Linking experience to renewals",
    body: [
      "Saying \"CSAT matters\" is a belief. Showing that customers with good support renew more is evidence.",
      "Work with your data team: split customers by their support experience (first contact resolved, reopened tickets, escalations, low CSAT) and compare renewal or repeat purchase rates.",
      "Be careful: unhappy customers may have other problems too. Call it a strong signal, not proof, and look for the same pattern across segments."
    ],
    ex: "Example numbers: customers whose issues were solved first time renewed at 92%; customers with two or more reopened tickets renewed at 84%. On a ₹100 crore renewal base, every point of renewal is ₹1 crore.",
    q: { q: "Your data shows low-CSAT customers churn more. What is the most credible way to say it?", opts: [
      "Low CSAT causes churn, full stop.",
      "Low CSAT is strongly linked to churn across segments; here is what that is worth if we close the gap.",
      "CSAT does not matter for revenue."
    ], a: 1, why: "It states the link honestly and turns it into a business value the room can act on." },
    act: "Ask your data team for renewal rate by support experience for the last four quarters." },

  { id: "value3", m: "value", t: "Support as a revenue team",
    body: [
      "Support creates revenue in at least four ways: <b>saves</b> (stopping a cancellation), <b>expansion signals</b> (spotting a customer ready to grow and passing it to sales), <b>faster adoption</b> (customers who get value renew), and <b>fewer defects</b> (feeding product the top issues).",
      "Track one of these with sales or customer success, so the number is shared, not claimed.",
      "\"Support-influenced revenue\" is a powerful line in a business review when it is counted fairly."
    ],
    ex: "Example: 120 cancellation requests a quarter go to a trained save desk; 35% are kept. At ₹2 lakh a year each, that is 42 customers and ₹84 lakh of yearly revenue kept.",
    q: { q: "Which is the most credible way to claim revenue impact?", opts: [
      "Count every renewal of any customer who ever contacted support.",
      "Track saves and expansion leads jointly with sales, with agreed rules.",
      "Estimate it from CSAT alone."
    ], a: 1, why: "Shared rules with sales make the number trusted instead of argued over." },
    act: "Pick one revenue lever (saves, leads, adoption, defects) and agree how to count it with its partner team." },

  // ---------- pnl ----------
  { id: "pnl1", m: "pnl", t: "Reading a P&L in five lines",
    body: [
      "<b>Revenue</b> − <b>cost of revenue (COGS)</b> = <b>gross margin</b>. Then subtract <b>operating expenses</b>: sales and marketing, research and development, general and admin. What remains is <b>operating profit</b> (EBITDA is close to it, before depreciation and amortisation).",
      "In many software and service companies, customer support sits in cost of revenue, so it directly moves gross margin, a number investors watch closely. In others it sits in operating expenses. Ask finance where yours sits.",
      "Once you know where you sit, you know which line of the P&L you defend."
    ],
    ex: "Example numbers: revenue ₹500 crore, cost of revenue ₹150 crore (support is ₹40 crore of it), gross margin ₹350 crore = 70%. Cutting support cost by ₹5 crore lifts gross margin by a full point.",
    q: { q: "If support sits in cost of revenue, saving ₹5 crore on ₹500 crore revenue changes gross margin by…", opts: ["0.1 points", "1 point", "5 points"], a: 1, why: "₹5 crore ÷ ₹500 crore = 1% of revenue, so one point of margin." },
    act: "Ask finance: which P&L line does support sit in, and what share of it are we?" },

  { id: "pnl2", m: "pnl", t: "Budget and variance: volume or rate?",
    body: [
      "When you are over or under budget, finance wants to know why in one sentence. Split the gap in two:",
      "<b>Volume variance</b> = (actual volume − planned volume) × planned cost per unit. <b>Rate variance</b> = actual volume × (actual cost per unit − planned cost per unit).",
      "This turns \"we are over budget\" into \"demand was higher than planned, and we actually got more efficient\"."
    ],
    ex: "Example numbers: budget ₹50 lakh for 50,000 contacts (₹100 each). Actual 57,500 contacts costing ₹55 lakh (≈₹95.65 each). Volume variance +₹7.5 lakh, rate variance −₹2.5 lakh. \"We are ₹5 lakh over because volume ran 15% above plan; efficiency gains clawed back ₹2.5 lakh.\"",
    q: { q: "Planned 40,000 contacts at ₹100. Actual 44,000. What is the volume variance?", opts: ["₹40,000", "₹4 lakh", "₹40 lakh"], a: 1, why: "4,000 extra contacts × ₹100 = ₹4,00,000." },
    act: "Explain last month's budget gap as volume plus rate, in one sentence." },

  { id: "pnl3", m: "pnl", t: "Fully loaded cost, opex and capex",
    body: [
      "A role's <b>fully loaded cost</b> is salary plus benefits, payroll taxes, tools, seat and space, and a share of management. Finance has a standard multiplier on salary; use theirs, not a guess.",
      "<b>Opex</b> is ongoing spend (salaries, subscriptions, BPO fees). <b>Capex</b> is investment in assets that last years, spread over time as depreciation. Some software builds can be capitalised; ask finance.",
      "Speaking in fully loaded terms makes your headcount and vendor comparisons credible."
    ],
    ex: "Example numbers: salary ₹8 lakh × a 1.3 multiplier = ₹10.4 lakh fully loaded. Comparing that to a BPO quote of ₹7 lakh per seat is now fair, before you weigh quality and control.",
    q: { q: "Why compare BPO pricing to fully loaded cost rather than salary?", opts: [
      "Because salary hides the real cost of an in-house seat",
      "Because BPO prices include salary only",
      "It makes no difference"
    ], a: 0, why: "Salary alone understates in-house cost and makes the comparison look better for in-house than it is." },
    act: "Ask finance for the fully loaded multiplier they use for your teams." },

  // ---------- case ----------
  { id: "case1", m: "case", t: "ROI and payback",
    body: [
      "<b>ROI = (benefit − cost) ÷ cost.</b> <b>Payback months = upfront cost ÷ monthly net benefit.</b>",
      "Leaders like payback because it is easy to picture: \"we get our money back in five months\".",
      "Always show where the benefit comes from (fewer contacts, less overtime, kept revenue) so finance can check it."
    ],
    ex: "Example numbers: a knowledge-base project costs ₹20 lakh upfront plus ₹1 lakh a month. It removes 2,500 contacts a month × ₹200 = ₹5 lakh. Net ₹4 lakh a month, so <b>payback in 5 months</b>. First-year ROI = (₹60 lakh − ₹32 lakh) ÷ ₹32 lakh ≈ 88%.",
    q: { q: "Upfront cost ₹30 lakh, net benefit ₹5 lakh a month. Payback?", opts: ["3 months", "6 months", "12 months"], a: 1, why: "₹30 lakh ÷ ₹5 lakh = 6 months." },
    act: "Use the ROI calculator in Tools on one idea you have been sitting on." },

  { id: "case2", m: "case", t: "Three options and the cost of doing nothing",
    body: [
      "Decision makers trust a case that shows choices. Present three: <b>do nothing</b>, <b>a minimum option</b>, and <b>your recommendation</b>.",
      "\"Do nothing\" is rarely free. Put a number on it: rising backlog, SLA penalties, churn risk, overtime, attrition.",
      "Then recommend one clearly. Options without a recommendation hand the thinking back to them."
    ],
    ex: "Do nothing: backlog grows 10% a month, SLA penalties ≈ ₹6 lakh a quarter. Minimum: 6 temporary agents, ₹9 lakh a quarter. Recommended: fix the top two contact drivers and add 3 agents, ₹7 lakh a quarter, and demand falls after month two.",
    q: { q: "Why include \"do nothing\" as an option?", opts: [
      "To fill space in the deck",
      "To show that standing still also has a cost",
      "Because finance always picks it"
    ], a: 1, why: "It reframes the ask: the question becomes which cost to pay, not whether to spend." },
    act: "For your next ask, write the cost of doing nothing in one line." },

  { id: "case3", m: "case", t: "Assumptions and sensitivity",
    body: [
      "Every business case rests on two or three assumptions. Name them out loud: volume, savings per contact, adoption.",
      "Show three cases: <b>conservative, expected, upside</b>. If it still works in the conservative case, say so; that is your strongest line.",
      "Ask finance to review the model before the meeting. Their name on it is worth more than any chart."
    ],
    ex: "Conservative: 1,500 contacts avoided a month, payback 9 months. Expected: 2,500, payback 5 months. Upside: 3,500, payback 3.5 months. \"Even in the conservative case it pays back within the year.\"",
    q: { q: "What makes a business case most credible to a CFO?", opts: [
      "One very optimistic number",
      "Clear assumptions, a conservative case that still works, and finance review",
      "Lots of slides"
    ], a: 1, why: "Credibility comes from honesty about uncertainty, not from the size of the number." },
    act: "Take one past proposal and write its conservative case." },

  // ---------- strategy ----------
  { id: "strategy1", m: "strategy", t: "Strategy is choices",
    body: [
      "A strategy says <b>where we play, how we win, and what we will stop doing</b>. If nothing is given up, it is a wish list.",
      "For support, the big choices are usually: which customers get which service level, what to automate, what to outsource, and where to invest in people.",
      "Business leaders are comfortable saying \"we will deliberately not do X\"."
    ],
    ex: "\"We will give enterprise customers a named team and 1-hour response. For small customers, self-service and community come first and email response moves to 24 hours. We stop phone support for password resets.\"",
    q: { q: "Which is a real strategic choice?", opts: [
      "Deliver excellent service to all customers",
      "Move small-customer support to self-service first and fund a named enterprise team",
      "Improve CSAT"
    ], a: 1, why: "It makes a trade-off. The others are goals everyone agrees with." },
    act: "Write one thing your function should stop doing, and what it would fund." },

  { id: "strategy2", m: "strategy", t: "Three horizons",
    body: [
      "<b>Horizon 1:</b> run today well (SLAs, quality, cost). <b>Horizon 2:</b> improve the next 12 months (new tools, process redesign, new sites). <b>Horizon 3:</b> transform in 2–3 years (AI-first support, new service models, support as a revenue line).",
      "Strong operators live in horizon 1. Business leaders protect a slice of every week for horizons 2 and 3, and talk about them in leadership meetings.",
      "A simple rule: block two hours a week for horizon 2 and 3 thinking, and bring one idea a month to your manager."
    ],
    ex: "H1: hit 90% SLA. H2: unify three ticketing tools into one by Q3. H3: by 2028, half of contacts resolved by AI agents with humans handling complex and high-value cases.",
    q: { q: "Your leadership update is all SLA and backlog. What is missing?", opts: [
      "More detail on SLA",
      "A view on horizons 2 and 3: what you are changing and where support is heading",
      "Nothing"
    ], a: 1, why: "Only talking about horizon 1 positions you as an operator, not a business leader." },
    act: "Write one horizon-3 idea for support in your Journal." },

  { id: "strategy3", m: "strategy", t: "Second-order thinking",
    body: [
      "First-order: \"Outsourcing Tier 1 cuts cost by 30%.\" Second-order: <b>\"and then what?\"</b> Knowledge leaves, escalations rise, product feedback slows, attrition moves to the vendor.",
      "Ask \"and then what?\" twice before you recommend any big move: build vs buy vs partner, BPO, AI, site changes.",
      "Naming the second-order effects, and how you will manage them, is what makes leaders trust your judgement."
    ],
    ex: "\"Moving Tier 1 to a partner saves ₹3 crore a year. The risk is slower product feedback, so we keep a 10-person in-house insight team and a weekly joint review.\"",
    q: { q: "AI could handle 40% of chats. What is a good second-order question?", opts: [
      "How fast can we cut headcount?",
      "If the easy contacts go to AI, what happens to agent skills, career paths and the cost of the harder contacts left?",
      "Which vendor is cheapest?"
    ], a: 1, why: "The remaining work becomes harder and more expensive per contact; planning for that is the leadership move." },
    act: "Pick a decision on the table and write two \"and then what?\" steps." },

  // ---------- exec ----------
  { id: "exec1", m: "exec", t: "Bottom line up front",
    body: [
      "Executives listen for the answer first. Lead with the <b>conclusion or the ask</b>, then give the reasons, then the detail if they want it.",
      "Test: if they stopped you after one sentence, would they have what they need?",
      "This also helps when you are put on the spot: you only need the first sentence ready."
    ],
    ex: "Instead of a story ending in a request: \"I need approval for 6 temporary agents for 8 weeks, ₹9 lakh, to clear the backlog before the year-end renewals. Two reasons…\"",
    q: { q: "Which opening is bottom line up front?", opts: [
      "So last month we started noticing some changes in volume…",
      "We should delay the tool migration by four weeks to protect year-end renewals.",
      "There are many factors to consider here."
    ], a: 1, why: "It states the recommendation in the first sentence." },
    act: "Rewrite the first line of your last status email so it leads with the bottom line." },

  { id: "exec2", m: "exec", t: "Metric to narrative: what, so what, now what",
    body: [
      "<b>What</b> happened (the number). <b>So what</b> does it mean for the business (money, customers, risk). <b>Now what</b> (your action or ask).",
      "Most ops reports stop at \"what\". The \"so what\" is where business leadership shows.",
      "Practise this daily with the So-what drill."
    ],
    ex: "What: first contact resolution fell from 78% to 71%. So what: about 4,000 extra repeat contacts (≈₹8 lakh a month), and repeat-contact customers renew less. Now what: two root causes fixed by the 15th; I need product to prioritise the refund bug.",
    q: { q: "Which part do ops reports most often leave out?", opts: ["What", "So what", "Charts"], a: 1, why: "The business meaning is usually missing, and it is the part executives care about most." },
    act: "Write this week's top metric as what / so what / now what." },

  { id: "exec3", m: "exec", t: "The one-pager",
    body: [
      "A one-pager forces clear thinking. Use <b>SCQA</b>: <b>Situation</b> (the context everyone agrees with), <b>Complication</b> (what changed or what is at risk), <b>Question</b> (the decision needed), <b>Answer</b> (your recommendation).",
      "Then: options considered, impact in numbers, risks and how you handle them, and a clear <b>ask with a date</b>.",
      "If it does not fit on one page, the thinking is not finished yet."
    ],
    ex: "Use the One-pager builder in Tools: it walks through each section and gives you a clean page to copy into email or a doc.",
    q: { q: "In SCQA, what is the Complication?", opts: [
      "The background everyone knows",
      "What changed or what is at risk, which creates the need to decide",
      "The recommendation"
    ], a: 1, why: "The complication creates tension; without it there is no reason to decide now." },
    act: "Build one one-pager this week on a real decision." },

  // ---------- influence ----------
  { id: "influence1", m: "influence", t: "Map your stakeholders",
    body: [
      "List the people who affect your big goals. Place each on <b>power</b> (can they decide or block?) and <b>interest</b> (do they care?).",
      "Know what each one is measured on. Typically: the CFO on cost, margin and predictability; the sales leader on bookings and renewals; the product leader on roadmap and adoption; the COO on efficiency and scale.",
      "Frame every ask in terms of their measure, not yours."
    ],
    ex: "To the CFO: \"This saves ₹1.5 crore a year with payback in 7 months.\" To the sales leader: \"This protects renewals for our top 50 accounts in Q4.\" Same project, two framings.",
    q: { q: "Who should get the most attention?", opts: [
      "Low power, low interest",
      "High power, high interest",
      "Everyone equally"
    ], a: 1, why: "Manage high-power, high-interest people closely; keep others informed or satisfied." },
    act: "Map your top eight stakeholders and write what each is measured on." },

  { id: "influence2", m: "influence", t: "Pre-wire the meeting",
    body: [
      "Big decisions are mostly made before the meeting. Meet key people one-to-one first, share the idea, and <b>ask for their concerns</b>.",
      "Fold their input in, and they arrive as supporters. No one likes surprises in front of peers.",
      "This suits leaders who prefer to speak when they have a point: you have already made your point in smaller rooms."
    ],
    ex: "Before the quarterly review, a 20-minute call with the finance partner: \"Here is the case for the AI pilot. What would make you comfortable?\" Their concern about licence cost goes into the proposal as a staged rollout.",
    q: { q: "What is the main goal of pre-wiring?", opts: [
      "To avoid presenting at all",
      "To surface concerns early so the meeting confirms rather than debates",
      "To lobby against others"
    ], a: 1, why: "It turns objections into improvements before the room sees them." },
    act: "Pick your next big ask and book two pre-wire conversations." },

  { id: "influence3", m: "influence", t: "Give to get",
    body: [
      "Influence across peers runs on trade. Know what you can give: <b>customer insight, data, early warning, flexibility on timing</b>.",
      "Product teams value the top 10 issues with volume and revenue at risk. Sales values early warning on at-risk accounts. Finance values predictable forecasts.",
      "Give first and regularly. When you need something, the account is already in credit."
    ],
    ex: "A monthly \"voice of the customer\" note to product: top 5 issues, contacts per issue, revenue at risk. Three months later, product prioritises your refund bug quickly because you have been their best source of data.",
    q: { q: "What does support have that other leaders want most?", opts: [
      "More meetings",
      "Customer insight and early warning, with numbers",
      "Headcount"
    ], a: 1, why: "Support sees customer reality first; packaged with numbers, it is valuable currency." },
    act: "Send one useful insight to a peer leader this week, unasked." },

  // ---------- presence ----------
  { id: "presence1", m: "presence", t: "Arrive with two points",
    body: [
      "Speaking only when you have a point is a good habit. The fix is to <b>prepare your points before every meeting</b>, so you always have them.",
      "Before each leadership meeting write two things: <b>one number with its \"so what\"</b>, and <b>one question</b> that shows business thinking.",
      "Over time, people learn that when you speak, it matters. That is a reputation, not a weakness."
    ],
    ex: "Point: \"Repeat contacts on billing doubled this month, about ₹6 lakh of extra cost, and those customers renew less.\" Question: \"What would we need to believe for the new pricing page to cut those contacts?\"",
    q: { q: "Best habit for someone who speaks only when they have a point?", opts: [
      "Force yourself to talk more, about anything",
      "Prepare one number and one question before each meeting",
      "Wait to be asked"
    ], a: 1, why: "It keeps your strength (substance) and removes the gap (silence)." },
    act: "Before every meeting this week, write your one number and one question." },

  { id: "presence2", m: "presence", t: "When you are put on the spot",
    body: [
      "Nerves at the start are normal and they fade. You already know you are fine after five minutes, so the goal is just to get through the first thirty seconds.",
      "Use a <b>bridge</b> to buy two seconds honestly: \"Good question. The short answer is…\" or \"Let me give you the headline, then the detail.\"",
      "Then use <b>PREP</b>: <b>Point</b>, <b>Reason</b>, <b>Example</b>, <b>Point again</b>. If you do not know, say what you do know and when you will have the rest. That reads as control, not weakness.",
      "Speak early: make a small contribution in the first five minutes of a meeting. It moves the nerves out of the way before the moment that matters."
    ],
    ex: "\"Good question. The short answer is yes, we can absorb the launch with current staff. Two reasons: volume forecasts show a 12% peak and we have 15% headroom. I'll confirm the weekend plan by Thursday.\"",
    q: { q: "The CEO asks a number you do not have. Best reply?", opts: [
      "Guess a number to sound confident",
      "\"I don't have the exact figure; it's around the level we saw last quarter. I'll send the exact number by 3 pm.\"",
      "Stay silent"
    ], a: 1, why: "Honest, gives what you know, and commits to a time. Never guess numbers in the room." },
    act: "Do two On-the-spot drills a day this week (Practice tab)." },

  { id: "presence3", m: "presence", t: "Ask the business question",
    body: [
      "One sharp question can show more business leadership than a long speech.",
      "Good business questions: <b>\"What would we have to believe for this to pay back?\"</b>, <b>\"What happens to cost to serve if this works?\"</b>, <b>\"Which customers does this help most, and are they the ones we most want to keep?\"</b>, <b>\"What are we stopping to do this?\"</b>",
      "Keep three of these ready on your phone for any meeting."
    ],
    ex: "In a pricing discussion: \"If we raise the entry price, contacts from small customers may rise in the first month. Should support be in the launch plan so we protect the conversion we're expecting?\"",
    q: { q: "Which question shows business thinking?", opts: [
      "When is the next meeting?",
      "What are we stopping in order to fund this?",
      "Can you share the slides?"
    ], a: 1, why: "It brings trade-offs and resources into the conversation." },
    act: "Save three business questions in your Journal and use one this week." }
];

// "So what?" drill: pick the version that sounds like a business leader.
window.SOWHAT = [
  { s: "Average handle time went down by 40 seconds.", opts: [
    "AHT is now 6 min 20 sec, our best ever.",
    "Shorter handling frees about 6 agents' worth of time, roughly ₹60 lakh a year, which we are putting into the new enterprise desk instead of hiring.",
    "The team did a great job on AHT this month."], a: 1 },
  { s: "CSAT rose from 86% to 90%.", opts: [
    "CSAT is up four points.",
    "Customers are happier with us.",
    "CSAT is up four points, and in the accounts that improved most, renewal intent rose too. That supports the Q4 renewal target of ₹40 crore."], a: 2 },
  { s: "Backlog grew to 9,000 tickets.", opts: [
    "Backlog is 9,000, mostly billing. If it is not cleared in two weeks, about 300 enterprise accounts renewing in December will wait over 5 days. I propose 2 weeks of overtime at ₹4 lakh.",
    "Backlog is very high and the team is stretched.",
    "Backlog increased 35% month on month."], a: 0 },
  { s: "Attrition fell from 38% to 26%.", opts: [
    "Attrition is down 12 points, great for morale.",
    "Lower attrition means about 40 fewer hires a year, saving roughly ₹50 lakh in hiring and ramp time, and new-joiner errors are down.",
    "We ran engagement programmes this year."], a: 1 },
  { s: "Chatbot containment reached 35%.", opts: [
    "The bot now handles 35% of chats.",
    "Net of customers who came back, the bot avoids 2,800 contacts a month, about ₹5.6 lakh, which funds the next phase with no new budget.",
    "The bot is performing better than the vendor promised."], a: 1 },
  { s: "First contact resolution dropped from 78% to 71%.", opts: [
    "FCR is down seven points; we will look into it.",
    "FCR dropped because of the new release.",
    "FCR fell seven points, about 4,000 extra repeat contacts (₹8 lakh a month). Two root causes are in the new refund flow; I need product to fix them this sprint."], a: 2 },
  { s: "Escalations to engineering doubled.", opts: [
    "Escalations doubled after the release; three bugs cause 60% of them, and they touch our top-50 accounts. Fixing them saves about 200 engineering hours a month.",
    "Engineering is getting more escalations.",
    "The team is escalating too much and needs training."], a: 0 },
  { s: "We launched support in a new language.", opts: [
    "We now support customers in Spanish.",
    "Spanish support went live, and the sales team can now close the 18 LATAM deals worth ₹12 crore that were waiting on local-language support.",
    "Our Spanish team of 12 is fully trained."], a: 1 },
  { s: "Quality scores reached 94%.", opts: [
    "QA is at 94%, above target.",
    "Quality is high, so we can reduce QA sampling by half and move 4 analysts to root-cause work that cuts contact volume.",
    "The QA team audited 6,000 interactions."], a: 1 },
  { s: "Phone volume fell 20% after the new help centre.", opts: [
    "Phone calls are down 20%.",
    "Customers like the help centre.",
    "Calls are down 20%, about 5,000 a month or ₹15 lakh at phone cost. The help centre paid back in 4 months. I recommend the same approach for billing next."], a: 2 }
];

// On-the-spot questions, as a senior leader might ask them.
window.SPOT = [
  { who: "CFO", q: "Support cost is up 12% but customers are only up 5%. Why?" },
  { who: "CEO", q: "If I gave you ₹1 crore tomorrow, what would you do with it?" },
  { who: "CEO", q: "What is support doing to help us hit the retention target this year?" },
  { who: "COO", q: "Should we move Tier 1 to an outsourcing partner?" },
  { who: "CEO", q: "How will AI change your organisation in the next two years?" },
  { who: "CRO", q: "Three of our biggest accounts complained about support last month. What happened, and what are you doing?" },
  { who: "CFO", q: "Can you deliver the same service with 10% less budget next year?" },
  { who: "CPO", q: "What are the top three product problems customers call about?" },
  { who: "CEO", q: "What is the one metric I should watch for support, and why?" },
  { who: "CFO", q: "What is the payback on the new ticketing tool?" },
  { who: "Board member", q: "How does customer support create value for this company?" },
  { who: "COO", q: "Why do you need more headcount when the bot is live?" },
  { who: "CEO", q: "What is the biggest risk in your area right now?" },
  { who: "CRO", q: "Can support help us sell more?" },
  { who: "CEO", q: "What would you stop doing if you had to cut one thing?" },
  { who: "CFO", q: "What does one point of CSAT mean in rupees?" },
  { who: "CPO", q: "We are launching a big redesign next month. Is support ready?" },
  { who: "CEO", q: "Where will support be in three years if everything goes well?" },
  { who: "COO", q: "How do you compare to industry benchmarks?" },
  { who: "CEO", q: "What are you most proud of this year, in business terms?" },
  { who: "CFO", q: "Why is your forecast always off by 10%?" },
  { who: "CRO", q: "Why did our renewal rate drop in the mid-market segment?" },
  { who: "CEO", q: "Give me your view: should we offer 24×7 phone support to every customer?" },
  { who: "HR head", q: "How do you keep your best people as we automate more work?" },
  { who: "CEO", q: "In one sentence, what is your strategy for next year?" },
  { who: "CFO", q: "Which of your costs could we turn from fixed into variable?" },
  { who: "CPO", q: "How should we use support data in roadmap decisions?" },
  { who: "CEO", q: "What should I be worried about that nobody is telling me?" },
  { who: "COO", q: "What would it take to run support from two sites instead of four?" },
  { who: "Board member", q: "How do you know your customers are getting value from the product?" }
];

// Daily strategic-thinking prompts.
window.PROMPTS = [
  "If you were the CEO for a day, what would you change about how the company uses support?",
  "Which customer segment costs the most to serve relative to the revenue it brings? What would you do about it?",
  "What is one thing support does today that a customer would never pay for?",
  "If contact volume doubled overnight, what would break first?",
  "Which competitor offers better service than you, and what is it costing your company?",
  "What would support look like if you rebuilt it from scratch today?",
  "Which of your metrics would your CFO find least convincing, and why?",
  "Where does support data reach the product roadmap, and where does it get lost?",
  "What decision have you been avoiding, and what is the cost of waiting?",
  "If AI handled all simple contacts, what new value would your people create?",
  "Which peer leader's goals could you help most this quarter?",
  "What is the single biggest driver of contacts that nobody owns?",
  "What would make the CFO see support as an investment instead of a cost?",
  "Which customers do you lose without ever hearing from them?",
  "What would you need to believe for a premium support tier to be profitable?",
  "If you had to cut 10% of cost without hurting customers, where would it come from?",
  "What is one assumption in your current plan that could be wrong?",
  "Which part of your operation would an outsider find surprisingly expensive?",
  "What will your function need to be great at in three years that it is not great at today?",
  "Where are you measuring activity when you should be measuring outcomes?",
  "What would happen to revenue if your best team lead left tomorrow?",
  "Which process exists only because of a problem someone else should fix?",
  "What story do your numbers tell about the customer this quarter?",
  "What would you do differently if support were its own business with its own P&L?",
  "Which bet would you make with 5% of your budget, and how would you know it worked?",
  "Where do sales promises create support costs later?",
  "What is the cost of one escalation, end to end?",
  "Which metric, if it moved, would make the CEO call you first?",
  "What did you learn from customers this week that the company should know?",
  "If you presented to the board for five minutes, what would you say?"
];

// Weekly reflection questions.
window.REFLECT = [
  "Where did I show business thinking this week (a number, a trade-off, a recommendation)?",
  "Which meeting did I speak in early, and what point did I make?",
  "What did I translate from an ops metric into money, customers or risk?",
  "Which stakeholder did I help, or pre-wire, this week?",
  "What would my CEO have wanted me to do differently?",
  "One thing to try next week:"
];

// Self-assessment competencies (rate 1 to 5).
window.COMPETENCIES = [
  "Know the numbers (cost, revenue, margin)",
  "Link support to revenue and retention",
  "Build business cases",
  "Think strategically (beyond this quarter)",
  "Communicate like an executive",
  "Influence peers and stakeholders",
  "Speak up with a point of view",
  "Stay composed when put on the spot"
];
