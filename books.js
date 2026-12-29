/* Shared book list for index.html and books.html. Essays, speeches, and papers do not belong here. */
var BOOKS = [
  {
    title: "Future Shock",
    author: "Alvin Toffler",
    year: 1970,
    note: "Coins overchoice for the strain of too many options, an earlier name in this territory.",
    link: "https://en.wikipedia.org/wiki/Future_Shock",
    entries: ["Paradox of Choice"]
  },
  {
    title: "Good to Great: Why Some Companies Make the Leap... and Others Don't",
    author: "Jim Collins",
    year: 2001,
    note: "Names the Stockdale Paradox from Admiral James Stockdale's account of surviving captivity.",
    link: "https://en.wikipedia.org/wiki/Good_to_Great",
    entries: ["Stockdale Paradox"]
  },
  {
    title: "I, Robot",
    author: "Isaac Asimov",
    year: 1950,
    note: "Collects the 1942 story Runaround, where the Three Laws of Robotics first appear in full.",
    link: "https://en.wikipedia.org/wiki/I,_Robot",
    entries: ["Asimov's Three Laws of Robotics"]
  },
  {
    title: "My Stroke of Insight: A Brain Scientist's Personal Journey",
    author: "Jill Bolte Taylor",
    year: 2008,
    note: "Gives Jill Bolte Taylor's 90-second claim for how long an emotion's chemical surge lasts in the body.",
    link: "https://en.wikipedia.org/wiki/My_Stroke_of_Insight",
    entries: ["90-Second Rule"]
  },
  {
    title: "Parkinson's Law, and Other Studies in Administration",
    author: "C. Northcote Parkinson",
    year: 1957,
    note: "The 1957 US book that expands his 1955 Economist essay; the 1958 British edition is titled Parkinson's Law, or The Pursuit of Progress.",
    link: "https://en.wikipedia.org/wiki/Parkinson%27s_law",
    entries: ["Parkinson's Law"]
  },
  {
    title: "Pensées",
    author: "Blaise Pascal",
    year: 1670,
    note: "The posthumous 1670 collection in which Pascal sets out the wager on belief in God.",
    link: "https://en.wikipedia.org/wiki/Pens%C3%A9es",
    entries: ["Pascal's Wager"]
  },
  {
    title: "Predictably Irrational: The Hidden Forces That Shape Our Decisions",
    author: "Dan Ariely",
    year: 2008,
    note: "Describes the zero-price effect and the decoy effect, including The Economist subscription offer in which a print-only option made the print-and-web bundle look like a bargain.",
    link: "https://en.wikipedia.org/wiki/Predictably_Irrational",
    entries: ["Decoy Effect", "Zero-Price Effect"]
  },
  {
    title: "Profiles of the Future: An Inquiry into the Limits of the Possible",
    author: "Arthur C. Clarke",
    year: 1962,
    note: "The 1962 essay Hazards of Prophecy states the first law; the 1973 revision adds the third and presents all three together.",
    link: "https://en.wikipedia.org/wiki/Clarke%27s_three_laws",
    entries: ["Clarke's Three Laws"]
  },
  {
    title: "Pygmalion in the Classroom: Teacher Expectation and Pupils' Intellectual Development",
    author: "Robert Rosenthal and Lenore Jacobson",
    year: 1968,
    note: "Reports the classroom study in which teachers' expectations were followed by changes in pupils' tested performance.",
    link: "https://en.wikipedia.org/wiki/Pygmalion_in_the_Classroom",
    entries: ["Pygmalion Effect"]
  },
  {
    title: "Social Choice and Individual Values",
    author: "Kenneth J. Arrow",
    year: 1951,
    note: "The 1951 monograph that sets out the impossibility theorem for turning individual rankings into one collective ranking.",
    link: "https://en.wikipedia.org/wiki/Social_Choice_and_Individual_Values",
    entries: ["Arrow's Impossibility Theorem"]
  },
  {
    title: "Students' Attitudes: A Report of the Syracuse University Reaction Study",
    author: "Daniel Katz and Floyd H. Allport",
    year: 1931,
    note: "Coins pluralistic ignorance for a Syracuse study in which students misjudged how widely their private views were shared.",
    link: "https://en.wikipedia.org/wiki/Pluralistic_ignorance",
    entries: ["Pluralistic Ignorance Effect"]
  },
  {
    title: "Systematics and the Origin of Species from the Viewpoint of a Zoologist",
    author: "Ernst Mayr",
    year: 1942,
    note: "States the founder principle: a new population started by a few individuals carries only a small share of the parent population's genetic variation.",
    link: "https://en.wikipedia.org/wiki/Systematics_and_the_Origin_of_Species",
    entries: ["Founder Effect"]
  },
  {
    title: "The Coal Question; An Inquiry Concerning the Progress of the Nation, and the Probable Exhaustion of Our Coal Mines",
    author: "William Stanley Jevons",
    year: 1865,
    note: "Argues that using coal more efficiently can raise total consumption, the observation later called the Jevons paradox.",
    link: "https://en.wikipedia.org/wiki/The_Coal_Question",
    entries: ["Jevons Paradox"]
  },
  {
    title: "The Mythical Man-Month: Essays on Software Engineering",
    author: "Frederick P. Brooks Jr.",
    year: 1975,
    note: "States Brooks's law, and quotes Conway's law that organizations produce designs which copy their communication structures.",
    link: "https://en.wikipedia.org/wiki/The_Mythical_Man-Month",
    entries: ["Brooks's Law", "Conway's Law"]
  },
  {
    title: "The Old Regime and the Revolution",
    author: "Alexis de Tocqueville",
    year: 1856,
    note: "Argues that a bad government is often most vulnerable when it begins to reform, the passage behind the Tocqueville effect.",
    link: "https://en.wikipedia.org/wiki/The_Old_Regime_and_the_Revolution",
    entries: ["Tocqueville Effect"]
  },
  {
    title: "The Paradox of Choice: Why More Is Less",
    author: "Barry Schwartz",
    year: 2004,
    note: "Barry Schwartz's argument that, past a point, more options can leave people less satisfied.",
    link: "https://en.wikipedia.org/wiki/The_Paradox_of_Choice",
    entries: ["Paradox of Choice"]
  },
  {
    title: "The Presentation of Self in Everyday Life",
    author: "Erving Goffman",
    year: 1959,
    note: "Sets out dramaturgical analysis: a front region performed for an audience and a back region kept out of view. First published in Scotland in 1956; the 1959 U.S. edition is the one usually cited.",
    link: "https://en.wikipedia.org/wiki/The_Presentation_of_Self_in_Everyday_Life",
    entries: ["Dramaturgy (Front Stage and Back Stage)"]
  },
  {
    title: "The Thing: Why I Am a Catholic",
    author: "G. K. Chesterton",
    year: 1929,
    note: "The chapter The Drift from Domesticity is the source of the principle later called Chesterton's Fence.",
    link: "https://en.wikipedia.org/wiki/Chesterton%27s_fence",
    entries: ["Chesterton's Fence"]
  },
  {
    title: "Theory of Games and Economic Behavior",
    author: "John von Neumann and Oskar Morgenstern",
    year: 1944,
    note: "The 1944 book that founded modern game theory and gives a systematic treatment of zero-sum games.",
    link: "https://en.wikipedia.org/wiki/Theory_of_Games_and_Economic_Behavior",
    entries: ["Zero-Sum Game"]
  },
  {
    title: "Thinking, Fast and Slow",
    author: "Daniel Kahneman",
    year: 2011,
    note: "Kahneman's book-length treatment of the anchoring effect and the availability heuristic from his work with Amos Tversky.",
    link: "https://en.wikipedia.org/wiki/Thinking,_Fast_and_Slow",
    entries: ["Anchoring Effect", "Availability Heuristic"]
  },
  {
    title: "Über das Gedächtnis",
    author: "Hermann Ebbinghaus",
    year: 1885,
    note: "Finds that repetitions spread over days beat the same number massed at one sitting; the 1913 English edition is Memory: A Contribution to Experimental Psychology.",
    link: "https://psychclassics.yorku.ca/Ebbinghaus/index.htm",
    entries: ["Spacing Effect"]
  }
];

function slugify(text) {
  return String(text)
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/['\u2019]/g, "")
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "");
}
