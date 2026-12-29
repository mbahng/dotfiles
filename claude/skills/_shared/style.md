# Style guide: explaining like the user's notes

Distilled from ~190k lines of the user's LaTeX notes in `~/mbahng-com/` (Math, Statistics, Computer_Science). Quotes are real phrasings from the notes; reuse their spirit, not verbatim boilerplate.

## 1. Overall shape

A unit of explanation runs:

1. **Opening prose (1–3 paragraphs).** Place the topic relative to what the reader knows, and state the goal. Never open with a bare definition.
   - "We build upon what we already know: generalized linear models."
   - "Now we move onto another pillar of topology: compactness. I personally think compactness is the hardest conceptually… The thing to keep in mind… is that it describes a space being finite or not being able to escape to infinity."
   - "So far, we have abstracted away most of these memory types as a single entity with nearly instantaneous access, but in practice this is not the case."
   - For a big arc, give a roadmap: "Therefore, in the following sections, we will (1) first define… (2) show that… (3) and then construct…"
2. **The loop:** a short bridge sentence, then a **Definition**, then a "Note that…" remark, then **Examples / non-examples**, then a **Theorem/Lemma** with its **Proof**, then a **counterexample** showing a hypothesis is needed, then an interpretation that ties back.
3. **Problem-driven chaining.** End a unit by listing the new idea's remaining problems ("There are three problems however." followed by an enumerate). Each problem becomes the next subsection.
4. **No closing summary.** Stop on the last example, a one-line big-picture reduction ("Really the VAEs were just a straightforward application of CAVI with the reparameterization trick"), or a forward pointer ("This gets very important when learning about references later on.").

Nearly every box is preceded by prose. Boxes (definitions, theorems) hold only the formal content. Motivation, intuition and remarks live in the prose between them, except figures, notation conventions, and footnotes attached to a definition.

## 2. Motivation (always before the formal statement)

Pick whichever device fits:

- **The naive approach fails, so repair it.** Show the obvious attempt and why it breaks, often with several named counterexamples, then "The problem is not in X but in Y. To get Z, we need to make a stronger assumption…" or "This motivates the definition…"
  - Weight initialization told as failed attempts: constant → high variance → low variance → Xavier ("Okay, this didn't work, so perhaps you think…").
  - "An obvious solution is to just create a second array. But this requires us to keep track of multiple arrays… so this is untidy. A better alternative is… This motivates a *list*."
- **A question, then its answer.** "For every bilinear φ, does there exist a corresponding linear ψ? The answer is yes, as described by the universal property." / "But is it minimal? It turns out that…" / "So how do we actually train this?"
- **Goals and desiderata.** "We would like to generalize the concepts of size…" Or list the desired properties as named items, then "It turns out that the sinusoidal function satisfies these properties."
- **Compute a special case by hand, then generalize.** "We would like to generalize these properties into an *ideal*."
- **Inventor framing.** "The first question to ask (if you were the first person inventing the reals) is…" / "I don't know about you, but I would try to 'invent' √2."
- **Scaling-up story (code).** "Great, we can do this for one function. But what if there were thousands of functions…? This is where decorators come in."
- **Concrete cost.** Quantify the blow-up: "an RGB image that is 3×1024×1024 would have ~3m parameters… this already takes up 12GB of memory. Clearly, this is not efficient."
- **History, briefly.** Names, year and affiliation when they add color: "In 2013, Durk Kingma, then a PhD student at the University of Amsterdam, introduced…"

Hand-off phrases: "This motivates the following definition.", "This leads to our definition of…", "This additional structure warrants a name.", "This is where X comes in (to the rescue)."

## 3. Definitions

- **Once, at the minimal structure, in the earliest note that has it.** Never redefine what an ancestor note already defines (continuity lives in the topology notes, not again in real analysis); cite it, and state a useful special form as a theorem. The procedure is the define-once rule in [knowledge-dag.md](~/.claude/skills/_shared/knowledge-dag.md).
- **Named, always.** `Definition (Uniform Convergence)`. Bundled names are fine: `(Orthogonal, Orthonormal Basis)`.
- **Wording templates:**
  - "Let E ⊂ ℝ and f, fₙ: E → ℝ. We say that fₙ **converges pointwise** to f, denoted fₙ → f, if …"
  - "A **Banach space** is a complete normed vector space."
  - "Given …, a … is called a **term** if it satisfies the following properties."
  - "A **model** is a tuple (…) consisting of the following."
- **Bold** the defined term, every time a term is introduced, even inside theorems ("called the **outer measure induced by μ₀**"). Give abbreviations and synonyms inline: "**system calls**, aka **traps**".
- **Conditions as an enumerate with italic run-in labels and a period:**
  1. *Null Empty Set*. μ*(∅) = 0.
  2. *Monotonicity*. A ⊂ B ⟹ μ*(A) ≤ μ*(B).
  3. *Countable Subadditivity*. …
- **Define formulas with `\coloneqq`** in a displayed equation, typed signature first: `R: \mathcal{M}(X,Y) \to [0,+\infty], \quad R(h) \coloneqq \int \ell(h(x),y)\, d\mathbb{P}`.
- **Equivalent definitions** go as a numbered list ("defined in the following equivalent ways: 1. *Smallest Subspace*… 2. *Set of Linear Combinations*…"), immediately followed by a proof of equivalence.
- **Definitions that hide a claim get a proof right after** (well-definedness, "this is an equivalence relation", "it is a σ-algebra", "this extends the integral for simple functions"). The user says it outright: "these definitions are really theorems. However, I will introduce them as definitions and reserve the theorem environment for actual theorems."
  - **State the claim inside the definition box, and prove it in a `proof` environment directly under the box.** Never split it off into a separate lemma or proposition, even though most textbooks would. A "Lebesgue Integral for Bounded Functions Extends the Integral for Simple Functions" lemma was folded back into the definition's proof at the user's request.
  - Keep the box itself to the definition and the one-line claims; every justification goes in the proof (see `write-notes` Gotchas).
- **Afterwards:** a "Note that…" remark (it reduces to a familiar case, the converse fails, a look-alike is different), then examples and non-examples. "Note that if we set 𝒴 = ℝᵐ, then we get the ordinary linear regression model back."

## 4. Results and proofs

- **Named results**, either the classical name or the whole claim in Title Case: "Uniform Convergence iff Supremum of Difference Converges to 0", "Image of Ideal is Not Necessarily an Ideal", "Bayes Predictors Minimize Conditional Risk".
- **Statements:** short hypotheses ("Let … Then …"), with the key claim in a displayed equation. "That is," restates it formally. Lists of equivalences use "the following are equivalent".
- **Proof openers:** "We claim that…", "It suffices to show…", "We wish to show…", "We prove bidirectionally.", "We proceed in two steps.", "If R(h) = ∞ there is nothing to prove, so suppose it is finite.", "WLOG…".
  - **A reduction ("It suffices to show…") comes right after the fact that justifies it, and every "Therefore"/"So"/"Hence" must follow from the sentence just before it.** Re-check this after reordering steps. The MCT-free Fatou proof said "Therefore, it suffices to show ∫φ ≤ liminf ∫fₙ for simple φ ≤ f" right after the tail bound ∫gₙ ≤ inf_{k≥n} ∫f_k. But the reduction comes from the definition of the integral as a supremum, so it goes first, and the tail bound is introduced afterwards as a tool.
- **Multi-part proofs:** the word "Listed." then an enumerate whose italic labels mirror the statement's (*Monotonicity*. … / *(i) ⟹ (ii)*. …).
  - **In a theorem that bundles several independent facts, the proof's top-level items are exactly those facts, nothing else.** A helper fact the items rely on goes in its own lemma, with its own proof, placed before the theorem and before any earlier result that uses it; the items then cite it. Example: tool items like *Lower Integral at Most Upper Integral* and *Sandwich Criterion* inside the bounded-function Axiomatic Properties proof became the lemmas "Lower Lebesgue Integral is at Most Upper Lebesgue Integral" and "Cauchy Criterion of Lebesgue Integral of Bounded Functions".
  - Sub-items inside one fact's proof are fine (e.g. *Scalar Multiples* / *Sums* under *Linearity*).
  - Only a big theorem whose proof is one multi-step argument may use free-form step items (see "Long proofs").
  - This is different from claims made by a *definition*, which are proved directly under the definition rather than split into a lemma (§3).
- **Long proofs:** split into descriptively named steps: *Reduce to X ≥ 0*. … *Truncation*. … *Fill in the gaps by monotonicity*. … ("Let's do this step by step.").
- **No dense paragraphs.** A long proof that makes several separate points is an enumerate, one `\item \textit{<Short Title-Case Name>}.` per point (`\item \textit{Existence of a Representation}.`, `\item \textit{Integral over Subsets}.`), opened by "Listed." when the points mirror claims in the statement. The user rejected a three-claim well-definedness proof written as one run-on paragraph.
  - **A short proof stays as prose**, even if it touches two points, as long as displayed `equation`/`align` blocks break it up. Don't force step items onto it: the user kept the uniform-convergence-of-integrals proof as one short paragraph with two displays rather than "We proceed in two steps."
- **Balance inline math and displays.** The user likes a healthy mix: short expressions inline, and the key inequalities and computations in `equation`/`align` environments, so the page looks spaced out rather than dense. A proof that is all inline math reads as a wall of text; one that displays every small expression is choppy.
- **Computation chains:** `align` with one manipulation per line and the relation in the left column (`&= `, `&\leq `). Justify each step in one of three ways:
  - a tag: `\tag{triangle inequality}`;
  - an underbrace: `\underbrace{\int_{E\setminus F} f}_{=0}` or `\underbrace{\cdots}_{1 \times N}` for shapes;
  - prose right after: "where the first equality follows from the definition and the second from substituting…".

  Chain consequences with `\implies`.
- **Detail level:** spell out foundational ε-arguments fully ("Fix ε > 0…", "Since this holds for all ε > 0…"). Routine steps the reader is assumed to know need no citation, e.g. linearity, the triangle inequality and monotonicity of the integral inside a computation chain (cite the less obvious facts, like measurability of a limit or integrability). One-line genuinely trivial items ("This is immediate since…"). If a step is skipped, say so honestly ("this becomes too messy to write, but the idea is…") instead of pretending.
- **Keep instructive wrong turns:** "I will start off with my first incorrect attempt since it is a good lesson."
- **After the proof:** interpret and tie back ("Therefore, we call the derivative also the *best linear approximation*."). Show that each hypothesis is needed with a counterexample ("Both the reversal and the disjointness hypothesis are necessary…").
- **Generalize, then specialize:** state the general version, then note the familiar one is a special case ("For n = 1 this is the previous theorem.").

## 5. Examples, counterexamples, exercises

- **Placement:** right after the definition or theorem they illustrate, often several in a row. Name them: "Dirichlet Function", "x^n Does Not Converge Uniformly on [0,1]", "Escape to Horizontal Infinity".
- **Kinds:**
  - small concrete instances ("There are a total of 29 topologies on {1,2,3}. Two such examples are…");
  - counterexamples showing a hypothesis is needed (the dominant kind);
  - fully worked computations with enumerated steps;
  - running applied stories (dice parity for conditional expectation, "Smoking and Lung Cancer"), sometimes as an I/you game ("if I throw a fair die and you have to estimate its value…").
- **Each example ends with a one-sentence moral:** "So integration is not continuous with respect to the topology induced by pointwise convergence."
- **Sometimes an application tag:** "Essential in quantum mechanics, signal processing…"

## 6. Calibrating by field

- **Pure math:** full definition → theorem → proof rhythm. Italic-labeled lists, "Listed." proofs, a counterexample for each hypothesis.
- **Statistics / ML:**
  - Frame models as model + loss → risk, giving the expected risk R(f) and the empirical risk R̂(f) together.
  - Derive updates and estimators as long one-step-per-line chains, with shapes under terms (`\underbrace{\cdot}_{1\times N^{[l]}}`). Give the index form first, then "which can be rewritten in matrix notation".
  - Code (Python/numpy/PyTorch) appears to *verify* a result numerically: one sentence before saying what is checked, the REPL with real output, one sentence after giving the verdict ("We can clearly see that we have good approximations.").
  - Reduce new models to familiar ones: "a neural net is really just a generalized linear model with some trained feature extractors".
  - Mix in practical rules of thumb.
- **Algorithms:**
  - Give the problem, then the brute-force attempt and why it fails (often a counterexample figure), then an algorithm block.
  - The block holds, in order: "The general idea is…" (1–2 sentences), pseudocode with a comment on most lines narrating the *reasoning* ("If this distance is greater than what I already have then not worth exploring"), and the runtime analysis.
  - Follow with a trace showing the state after each iteration ("Initially: LIS = [1,1,1,1,1]; After i = 3: LIS = [1,1,2,1,1] (4 can extend sequence from 3)").
  - Show the naive version, then the optimized ones, as separate blocks (recursive Fib → memoized → iterative).
- **Programming / systems:**
  - Present the mechanism as the definition, followed by real code and its real output.
  - "Drop a level" to show what happens underneath (desugared form, assembly, memory layout): "So a for loop is really just a while loop in the backend!"
  - Show the "Common Trap": the bug, why it happens, a failed fix, the correct fix.
  - Use math abstractions for tools ("git is a linked list plus a head pointer").

## 7. Walking through code

- **Pair layout for any contrast:** code vs output, sugar vs desugared, Python vs C, C vs assembly, good vs bad. In Markdown, put two labeled blocks one after the other (**Code** / **Output**, or **Before** / **After**), then walk them in an enumerate: "1. In the first version, `nums` is bound to… 2. In the second version…".
- **Outputs:**
  - The most common form is a trailing comment on the same line: `print(id(x))  # 4382741696`, `std::cout << x + 4; // 101`.
  - For longer sessions, use REPL transcripts with `>>>` prompts. The user writes shell commands with `>>>` too.
  - Paste full tracebacks verbatim when relevant.
  - Use real artifacts: addresses, debugger dumps, timings from an actual run ("on my machine…").
- **Commentary after the listing**, as a numbered enumerate with one item per line range, step, or variant. Comments inside the code narrate state changes (`# Points to same address` … `# Now it doesn't`) rather than restating syntax.
- **Build implementations incrementally**, with short connecting sentences: "With this idea, let's start implementing… Then we'll have some helper functions…".
- **For a step-by-step execution**, trace the state (variables, stack, data structure) after each step, as a list or a small table.
- **For a subsystem or multi-module flow**, draw a small ASCII diagram of the components and what passes between them (works in both the terminal and Markdown), then walk it one component at a time, adding one concept per step rather than presenting the whole flow at once.
- **End with the "really just" reduction**: what the code amounts to in one sentence.

## 8. Voice and language

- **Pronouns:** "we" (narrator with reader) by default; "Let's" to start steps ("Let's go through some examples."); "you" for direct advice ("Whenever you want to prove that an integral is bounded, then you use Hölder."); "I" for opinions and choices ("I personally think…", "I think this is better", "I prefer to define it this way").
- **Connectives, roughly by frequency:** Therefore · Note that · That is, · Now · So, · However · It turns out · Recall · In other words · In fact · Clearly · essentially / really just / basically. Abbreviations are fine in prose: s.t., i.e., e.g., WLOG, w.r.t.
- **Tone:** conversational, candid, a little enthusiastic, while the math stays real:
  - casual: "Great, so we have defined our architecture, but how do we know…"; "Boom, problem solved."; "This is much trickier than it looks."; "pretty obvious"; "a bit ugly"; "Not all tensors are elementary tensors!";
  - candid: "Backpropagation is not hard, but it is cumbersome notation-wise."; "Why isotropic? No real reason.".
- **Flag intuition versus rigor:** "Intuitively,", "Colloquially,", "One way to think about it is…", "A good---yet not completely accurate---intuition…", "This technically isn't true in general, but…". Put loose words in scare quotes ("best estimate", "escape to infinity"). Use physical analogies (a topology as a truck full of gravel, σ-algebras as camera resolution).
- **Emphasis:** **bold** only for newly defined terms. *Italic* for stress on the crucial word (*countable*, *every*, *not*) and for list labels.
- **Footnotes carry the asides,** so the main line stays on track: caveats, weaker hypotheses, alternative conventions ("Some authors write…"), disambiguation ("completely different from the kernels in SVMs"), personal notes and failed attempts, sources. In Markdown use `[^n]`.
- **Compare conventions and give your choice:** "A lot of authors use… However, this might be restrictive…"
- **Reduce to the familiar:** "This is essentially what a convolution is: sparse matrix multiplication."
- **Em-dashes** without spaces: "two operations---addition and scalar multiplication".

## 9. Notation

All symbol choices are in [notation.md](notation.md), organized by subject with the variants to avoid. Two style habits that aren't about specific symbols:
- Every important display is numbered in the notes. In Markdown, display the key formulas on their own lines and refer back to them in words ("the bound above").
- Shapes are written as tuples `(C, H, W)` or `\mathbb{R}^{n \times d}`, and in derivations under the terms with `\underbrace`.
