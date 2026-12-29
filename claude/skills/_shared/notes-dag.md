# Note dependencies

Which of the user's notes at `~/mbahng-com` may cite which. The notes are layered: a note builds on the notes before it, and a reader who opens one should never be sent ahead to material it hasn't reached. Read this before citing, linking, or placing material across notes: writing or cleaning notes, proposing where a missing result belongs, or choosing which note to cite.

## Rules

- **Define everything once, at its minimal structure, in the earliest note that has that structure.** The user hates repetition: continuity is defined once for topological spaces in Point_Set_Topology, and real analysis cites it rather than redefining it. Before writing or proposing any definition or result:
  1. Find the **minimal structure** it needs (a set, an order, a group, a topological space, a metric space, a normed or inner product space, a measure space, a probability space, …) **in its formulation at the highest mathematical rigor**, which is how the user wants every concept learned. Don't use an elementary version that just happens to need less. For example, the Euler–Lagrange equations can be derived with a one-variable ε-derivative and integration by parts, but rigorously the action is a functional on a Banach space of paths, and stationarity means its Fréchet derivative vanishes. So they live in Functional_Analysis, not Multivariate_Analysis.
  2. Find the **earliest note in this graph that has that structure**, among the current note and its ancestors (parents, grandparents, …). That note is the definition's home.
  3. If the home already has it, **cite it** from the current note. A special form that's genuinely useful here (the ε-δ form of continuity on ℝ) is stated in the current note as a theorem or characterization linked to the general definition, not as a new definition.
  4. If the home doesn't have it yet, **propose adding it there** (which note, which section, and the structure it needs) and cite it from the current note once it exists. Writing into an ancestor note is a change to another note: say so and let the user decide; don't redefine it locally as a stopgap.
  5. If the minimal structure lives only in a note that isn't an ancestor, that's a missing dependency: propose it as the next rule says.
- **A note may cite its ancestors**: its parents below, their parents, and so on. Within a note, it may cite boxes that come earlier (the `\include` order in `paper.tex`, then line order).
- **Anything else is a forward reference**: a `\hyperref` into a note that isn't an ancestor, or to a later box in the same note. The user strongly prefers none. The one exception is text that explicitly previews a later result ("we'll see in … that …"); a forward link that a step of an argument depends on is never fine.
- **Propose missing dependencies; never assume them.** When a note needs something from a note that isn't its ancestor (a link, a proof step, a placement) and that isn't just an explicit preview, don't link it and don't edit this file. Tell the user explicitly, as its own item: the proposed dependency `<Subject>/<Note> → <Subject>/<Note>`, the result it's needed for, and why it can't reasonably be stated in the citing note or moved into a common ancestor. The user decides whether to add it; only then does this file change.
- **Category_Theory is two-way:** it may cite any note, and any note may cite it.
- **Mutual pairs:** Set_Theory and Abstract_Algebra may cite each other, as may Abstract_Algebra and Point_Set_Topology, and Optimization and Sampling; each of a pair inherits the other's ancestors.
- **Statistics, Computer_Science, and Physics build on Math:** every Statistics, Computer_Science, and Physics note may cite any Math note (`Math/*` as a parent means every Math note), while a Math note citing them is a forward reference. These subjects don't cite each other unless a line below says so.
- **Unconstrained:** notes not listed here (Combinatorics, Number_Theory, the other Statistics and Computer_Science notes such as RNN, SLAM, or Blockchain, and the smaller subjects). Their links into Math are fine by the rule above.

## Parents

One line per note, `Subject/Note: parents`, using the folder names in `~/mbahng-com`. `*` means every note; `Math/*` means every Math note. Scripts parse these lines: keep the format.

<!-- dag:start -->
- Math/Logic:
- Math/Set_Theory: Math/Logic, Math/Abstract_Algebra
- Math/Abstract_Algebra: Math/Set_Theory, Math/Point_Set_Topology
- Math/Point_Set_Topology: Math/Abstract_Algebra
- Math/Algebraic_Topology: Math/Abstract_Algebra, Math/Point_Set_Topology
- Math/Linear_Algebra: Math/Abstract_Algebra, Math/Point_Set_Topology, Math/Algebraic_Topology
- Math/Univariate_Analysis: Math/Linear_Algebra
- Math/Multivariate_Analysis: Math/Univariate_Analysis
- Math/Complex_Analysis: Math/Univariate_Analysis, Math/Multivariate_Analysis
- Math/Measure_Theory: Math/Complex_Analysis
- Math/Functional_Analysis: Math/Measure_Theory
- Math/Probability_Theory: Math/Functional_Analysis, Math/Measure_Theory
- Math/Stochastic_Processes: Math/Probability_Theory
- Math/Concentration_of_Measure: Math/Probability_Theory, Math/Stochastic_Processes
- Math/Ordinary_Differential_Equations: Math/Functional_Analysis, Math/Measure_Theory
- Math/Partial_Differential_Equations: Math/Functional_Analysis, Math/Measure_Theory, Math/Ordinary_Differential_Equations
- Math/Differential_Geometry: Math/Multivariate_Analysis
- Math/Representation_Theory: Math/Differential_Geometry
- Math/Category_Theory: *
- Statistics/Information_Theory: Math/*
- Statistics/Optimization: Statistics/Information_Theory, Statistics/Sampling
- Statistics/Sampling: Statistics/Information_Theory, Statistics/Optimization
- Statistics/Decision_Theory: Statistics/Information_Theory, Statistics/Optimization, Statistics/Sampling
- Statistics/Frequentist_Inference: Statistics/Decision_Theory
- Statistics/Bayesian_Inference: Statistics/Frequentist_Inference
- Statistics/Learning_Theory: Statistics/Frequentist_Inference, Statistics/Bayesian_Inference, Statistics/Decision_Theory
- Statistics/Causal_Inference: Statistics/Learning_Theory
- Computer_Science/DSA: Math/*
- Computer_Science/Theory: Computer_Science/DSA
- Computer_Science/Adv_Algorithms: Computer_Science/Theory
- Computer_Science/Architecture: Computer_Science/Adv_Algorithms
- Computer_Science/Assembly: Computer_Science/Architecture
- Computer_Science/C: Computer_Science/Assembly
- Computer_Science/CPP: Computer_Science/C
- Computer_Science/Compilers: Computer_Science/CPP
- Computer_Science/Operating_Systems: Computer_Science/Compilers
- Computer_Science/Python: Computer_Science/Operating_Systems, Computer_Science/Compilers
- Computer_Science/Javascript: Computer_Science/Operating_Systems, Computer_Science/Compilers
- Computer_Science/Networks: Computer_Science/Python, Computer_Science/Javascript
- Computer_Science/Distributed_Systems: Computer_Science/Networks
- Computer_Science/Databases: Computer_Science/Networks, Computer_Science/Distributed_Systems, Computer_Science/Operating_Systems, Computer_Science/Compilers
- Computer_Science/Quantum_Computing: Math/*
- Physics/Classical_Mechanics: Math/*
- Physics/Quantum_Mechanics: Physics/Classical_Mechanics, Math/*
<!-- dag:end -->

Measure_Theory's single parent Complex_Analysis gives it every note above it, and Functional_Analysis's parent Measure_Theory does the same; that is the user's "any of the previous topics". Differential_Geometry gets Linear_Algebra, Abstract_Algebra, Point_Set_Topology, and Algebraic_Topology through Multivariate_Analysis. Causal_Inference's single parent Learning_Theory gives it every Statistics note above it. In Computer_Science, DSA's parent `Math/*` passes every Math note down the whole chain; Theory is the automata, computability and complexity note, and Quantum_Computing cites Math only (the user named Probability_Theory and Linear_Algebra), no other CS note. In Physics, Quantum_Mechanics builds on Classical_Mechanics (the Hamiltonian formalism, canonical quantization, the classical limit). Classical_Mechanics has no source folder yet: its only version is chapter 2 of the compiled `Physics/Physics.pdf` (2021), and the line above reserves the folder name for when it gets one.
