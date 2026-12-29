# Notation: exactly what the user writes

Measured over the user's notes in `~/mbahng-com/` (Dec 2026) with grep counts; "not" lists the variants the notes avoid. Read §0–1 always, then the section(s) for the topic, and §10 whenever you write or edit the notes' `.tex` source. When a topic isn't covered here, grep the relevant subject folder for how the object is introduced (`\begin{definition}` blocks) before choosing a symbol.

## 0. Conflict rules

- **Prefer the newest, polished style.** Newest are Measure_Theory, Probability_Theory, Learning_Theory, Decision_Theory, Frequentist_Inference, Causal_Inference, Optimization, Multivariate `higher_order_derivatives.tex`, and Linear_Algebra tensors. Older and rougher are Set_Theory, Number_Theory, Differential_Geometry, the ODE notes, the DSA notes, and the old ML files (MLP, RNN, VAE, LinReg, LinClass, Bayesian).
- **Some conventions depend on the subject.** Follow the section for the topic: indicator, set-builder separator, ⊂ vs ⊆, bold vectors, and Σ vs 𝒜 all vary.
- **Writing into an existing note: match that note.** If the note is internally consistent and differs from this file (e.g. an older note), follow the note so it stays consistent, and mention the difference to the user. The newest-style rule above is for explanations, new notes, and notes that are inconsistent.
- **Never copy notation from transcribed textbook exercises** (Rudin, Munkres, Durrett, Folland). Those carry `P(…)`, `\Rightarrow`, `\{x_n\}`, `\mathcal{T}`, bold vectors and so on that the user's own text doesn't use.

## 1. Universal conventions (all subjects)

| Concept | Write | Not | Notes |
|---|---|---|---|
| definition by formula | `\coloneqq` | `:=`, `\triangleq`, `\equiv` | ≈900 uses vs 3. Chained: `\iota(v,w) \coloneqq v \otimes w \coloneqq [(v,w)]` |
| subset | `\subset` (means ⊆) | `\subseteq` (except where noted) | Proper: `\subsetneq`. Superset `\supset`. Exceptions: new stats/learning theory and CT use `\subseteq` |
| implication | `\implies`, `\iff` | `\Rightarrow` (reserved: proof direction labels, natural transformations, grammar derivations) | Used inline in prose chains: `x \not\in A \implies x \in X \setminus A` |
| proof direction label | `$(\Rightarrow)$`, `$(\Leftarrow)$`; `(i) $\Rightarrow$ (ii)` between listed statements | `$(\rightarrow)$`, `$(\implies)$`, `($\Rightarrow$)` | Only labels which half of a proof follows. Older notes use `\rightarrow` |
| function signature | `f: X \to Y` (plain colon, no space before) | `f \colon X \to Y`, `f : X` | `\rightarrow` only in older files. The domain inclusion can go inline: `f: E \subset \mathbb{R}^n \to \mathbb{R}^m` |
| map with rule | `f: X \to Y, \quad f(x) \coloneqq \ldots` or `x \mapsto \ldots` | `\longmapsto` | `\quad` or `\qquad` between the signature and the rule |
| preimage, image | `f^{-1} (B)` (space before the paren is common), `f(A)` | | Restriction `f|_{A}` (never `\restriction`) |
| composition | `g \circ f` | | |
| numbers | `\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}, \mathbb{C}`, generic field `\mathbb{F}` | bold **R**, `\R` macros, `\mathbb{K}` | ℕ = {0,1,2,…} formally, but analysis indexes from n = 1. Probability writes `\mathbb{N}_0` when 0 matters |
| Euclidean space | `\mathbb{R}^n` (`\mathbb{R}^d` in ML) | `\mathbb{R}^{n}` | Matrices `\mathbb{R}^{m \times n}` / `\mathbb{F}^{m \times n}` |
| infinity | `+\infty` (explicit plus) | bare `\infty` in codomains/bounds | `[0, +\infty]`, `\sum x_n < +\infty`. Limits still read `n \to \infty` |
| epsilon, phi | `\epsilon`, `\varphi` | `\varepsilon` (DG only), `\phi` | `\Phi` for capital |
| empty set, not-in | `\emptyset`, `\not\in` | `\varnothing`, `\notin` | |
| complement, difference | `A^c` (relative to an ambient set), `X \setminus A` | `A - B`, `\backslash` | Databases are the exception: `R - S` |
| disjoint union | `A \sqcup B`, `\bigsqcup_{k=1}^\infty A_k` | `\amalg`, `\dot\cup` | Used for partitions and countable additivity |
| families | `\{A_\alpha\}_{\alpha \in A}` (Greek index, braces; index set A, I or J) | | `\bigcup_{\alpha \in A} A_\alpha`; inline in prose `\cup_n A_n` |
| sequences | `(x_n)` or `(x_n)_n`; subsequence `(x_{n_k})_k`; `(x_n) \subset E` | `\{x_n\}` (that's a set), `(x_n)_{n \in \mathbb{N}}` | |
| primes | `x^\prime`, `f^{\prime\prime}` | `x'` | |
| optimizer | `x^\ast`, `\theta^\ast` | `x^*` | `^\ast` everywhere (outer measure `\mu^\ast`, dual `X^\ast`) |
| ellipsis | `\ldots`, even between operators (`x_0 \leq x_1 \leq \ldots`) | `\dots` | `\cdots` inside matrices and long operator chains |
| delimiters | **sized by hand**: `\big( \big)`, `\Big( \Big)`, `\bigg( \bigg)`, growing outward; same for `[`, `\{`, `|` | **never** `\left( \right)`, `\left[`, `\left\{`, `\left|`, `\middle|` | `\ell\big(h(x), y\big)`, `\mu \bigg( \bigsqcup_k A_k \bigg)` |
| operator arguments | braces habit: `\sin{t}`, `\log{x}`, `\det{(A - tI)}`, `\sup{E}`, `\dim{V}` | | Definition boxes also use parens: `\ker(f)` |
| text in math | `\text{ for all } x \in E`, `\text{ if }`, `\text{ s.t. }`, `\text{ a.e.}` (spaces inside) | `\forall` in displays | Inline quantifiers: "$\forall \epsilon > 0$, $\exists N \in \mathbb{N}$ s.t." then a display |
| prose abbreviations | s.t., i.e., e.g., iff, WLOG, w.r.t., a.e., a.s. | | |
| integral differential | `\, d\mu`, `\,dx` (italic d, thin space) | `\mathrm{d}x` | |
| sizing names | upright operators via macros: `\argmin`, `\argmax`, `\Var`, `\Cov`, `\Corr`, `\Tr`, `\Span`, `\rank`, `\Sym`, `\im` (prints **Im**), `\ker`, `\GL`, `\SL`, `\Hom`, `\End`, `\Aut`, `\Lip`, `\TV`, `\prox`, `\dom`, `\elbo` (ELBO) | `\mathrm{tr}`, `\operatorname{Im}` written ad hoc | See §9 for writing these in Markdown |
| iid | `X_1, \ldots, X_n \overset{\text{iid}}{\sim} \mathbb{P}` (macro `\iidsim`) | | prose "iid" |
| independence | `X \indep Y` (⫫) | `X \perp Y` | |

## 2. Sets, relations, foundations

| Concept | Write | Not / notes |
|---|---|---|
| sets and elements | capitals `A, B, C`, ambient `X`, elements lowercase `x \in A`; collections of sets `\mathcal{F}, \mathcal{A}, \mathcal{S}, \mathcal{C}` | `\mathscr` is reserved for topology (`\mathscr{T}, \mathscr{B}`) and filtrations |
| set-builder | `\{x \in A \mid P(x)\}` in set theory, algebra, topology and probability; `\{x \in X \colon P(x)\}` in measure theory, analysis and new stats | Never a bare `|` |
| power set | `\mathcal{P}(X)` in set theory and cardinality; `2^X` as the codomain of set functions or measures and in topology | The notes state `\mathcal{P}(A) = 2^A` |
| cardinality | `|X|`; cardinals `\kappa, \lambda`; `\aleph_0`; continuum `2^{\aleph_0}` | `\mathfrak{c}` rare |
| equipotent | `A \approx B` | |
| symmetric difference | `A \triangle B` | |
| ordered pair, product | `(a, b)`, `A \times B`, `\prod_{i \in I} S_i`, `A^p` | |
| relation | `R \subset A \times A`, `aRb` | Properties: `\item \textit{Reflexive}. For all $a \in A$, $aRa$.` |
| equivalence | `\sim`, class `[x] \coloneqq \{y \in A \mid y \sim x\}`, quotient `X/{\sim}` (or `\frac{X}{\sim}`), quotient map `\iota: X \to X/{\sim}` | `\iota` is the default name for canonical maps and embeddings |
| order | `(X, \leq)`, strict derived from ≤ | `\le`, `\preceq` |
| intervals | `[a, b)`, `(a, b]`; finite index set `[n] = \{1, \ldots, n\}` (Theory CS: `[k] = \{0,\ldots,k-1\}`) | |
| ordinals | `\omega`, successor `S(n) = n \cup \{n\}` | |
| indicator | measure theory (older) `\chi_A`; probability, stats and new MT `\mathbbm{1}_A`, `\mathbbm{1}\{X > t\}` | Use `\mathbbm{1}` for new writing unless explaining older MT |
| sup/inf | `\sup_{x \in E} |f(x)|`, `\sup{E}` | |
| limsup of sets | `\limsup_{n \to \infty} A_n \coloneqq \bigcap_{n=1}^\infty \bigcup_{m=n}^\infty A_m` | |
| constructions | operations subscripted by their set: `(\mathbb{Z}, +_{\mathbb{Z}}, \times_{\mathbb{Z}}, \leq_{\mathbb{Z}})`, `0_{\mathbb{R}}`; variants `\mathbb{R}_D, \mathbb{R}_C` | |
| logic | ZFC formulas `\forall A \forall B \big[ \ldots \big]` with `\land, \lor, \neg`; Logic notes `\wedge, \vee`; truth values `\{T, F\}` | |
| congruence | `a \equiv b \pmod{n}` | |

## 3. Topology and geometry

| Concept | Write | Not / notes |
|---|---|---|
| topological space | `(X, \mathscr{T})`; topologies on X, Y: `\mathscr{T}_X, \mathscr{T}_Y`; second topology `\mathscr{T}^\prime` or `\mathscr{U}` | Never `\tau`; avoid `\mathcal{T}`. Footnote rule: "script letters for topologies, capitals for sets". Often just "Let $X$ be a topological space" |
| open sets | `U \in \mathscr{T}`; open nbhd of x: `U_x` (`U_x \ni x`); punctured `U_x \setminus \{x\}` | |
| basis, subbasis, cover | `\mathscr{B}` (elements `B`), `\mathscr{S}`, `\mathscr{C}`; indexed cover `\{U_\alpha\}_{\alpha \in A}` | |
| discrete, indiscrete | `2^X`, `\{\emptyset, X\}` | |
| closure, interior, exterior, boundary | `\overline{S}`, `S^\circ`, `S^e`, `\partial S`; `X = S^\circ \sqcup \partial S \sqcup S^e` | `\Int`, `\bar{S}` |
| limit points | derived set `S^\prime` | |
| metric space | `(X, d)`, `d: X \times X \to \mathbb{R}`; pairs `(X, d_X), (Y, d_Y)`; ρ for a second or codomain metric | |
| balls | proofs: `B_\epsilon (x)`, `B_r (x)`; formal def: `B(x, r) \coloneqq \{y \in X \mid d(x, y) < r\}`; punctured `B_\epsilon^\circ (x)` | Careful: `^\circ` is punctured on balls and interior on sets |
| diameter, bounded metric | `\text{diam}\, A`, `\Tilde{d}(x,y) \coloneqq \min{\{d(x,y), 1\}}` | |
| continuity | `f: (X, \mathscr{T}_X) \to (Y, \mathscr{T}_Y)` | |
| homeomorphic | `X \cong Y` | `\approx`, `\simeq` (that's homotopy) |
| subspace, product, quotient | `\mathscr{T}_Y = \{U \cap Y \mid U \in \mathscr{T}_X\}`; `\prod_{\alpha \in A} X_\alpha`, projections `p_\alpha` or `\pi_\beta`; quotient `X/{\sim}`, quotient map `p` | |
| standard spaces | `S^1, S^n, D^n, T^2, \mathbb{RP}^n, [0, 1]` | `\mathbb{S}^n`, `\mathbb{R}P^n`, `I` for [0,1] |
| homotopy | `f \simeq g` via `H: X \times [0, 1] \to Y`, `H(x,0) = f(x)`; homotopy equivalence `X \simeq Y` with `g \circ f \simeq \id_X` | |
| paths and loops | `f, g: [0, 1] \to X` (not γ); reverse `\overline{f}(t) = f(1 - t)`; pointed space `(X, x_0)`; path homotopy `f \simeq_p f^\prime` with variables `(s, t)` (s path, t deformation); path-connected relation `x \sim_p y` | |
| path composition | `f \ast g`, `(f \ast g)(s) \coloneqq \begin{cases} f(2s) & \text{ if } 0 \leq s \leq \frac{1}{2} \\ g(2s - 1) & \text{ if } \frac{1}{2} \leq s \leq 1 \end{cases}` | |
| fundamental group | `\pi_1 (X, x_0)`, `[f] \ast [g] \coloneqq [f \ast g]`, induced map `k_\ast ([f]) \coloneqq [k \circ f]`; `\pi_1 (S^1) \simeq \mathbb{Z}` | |
| covering space, lift | `p: \widetilde{X} \to X`, lift `\Tilde{f}` with `p \circ \Tilde{f} = f` | `\widetilde` for spaces, `\Tilde` for maps |
| identity | `\id_X` (lowercase id in AT) | |
| manifolds (DG) | `M, N`, points `p, q`; chart `(U, \varphi)`, second chart `(V, \psi)`; atlas `\mathcal{A}`; transition `\psi \circ \varphi^{-1}`; coordinate rep `\hat{F} \coloneqq \psi \circ F \circ \varphi^{-1}` | |
| smooth structure | `C^\infty (M)`, half-space `\mathbb{H}^n` | `\mathcal{C}^\infty` |
| tangent | `T_p M`, `TM \coloneqq \bigsqcup_{p \in M} T_p M`, `T_p^\ast M`; coordinates with upper indices `x^i`; `\frac{\partial}{\partial x^i}\bigg|_p` | `\partial_i` |
| push/pull | `F_\ast: T_p M \to T_{F(p)} N`, `F^\ast` | `dF_p` |
| forms | `\Lambda^k (T_p M)`, k-forms `\mathcal{A}^k (M)`, `dx^I`, `\omega \wedge \eta`, `d \circ d = 0`; vector fields `\mathcal{T}(M)` | `\Omega^k`, `\mathfrak{X}(M)` |
| Lie | `\mathfrak{g}`, bracket `[X, Y]` | |

## 4. Algebra and linear algebra

| Concept | Write | Not / notes |
|---|---|---|
| structure tuples | general `(A, \ast_1, \ldots, \ast_n)`; semigroup `(S, \cdot)`; monoid `(M, \cdot, e)`; group `(G, \cdot)` (product written `xy`; `+` only for abelian); ring/field `(R, +, \times)` | |
| groups | `G, H, K`; elements `a, b, c` or `g, h`; identity `e` (`e_G, e_H` when two groups appear); inverse `a^{-1}` | Never 1 for an abstract group identity |
| subgroup, normal | "subgroup $H \subset G$" (proper `\subsetneq`); "normal subgroup $N \subset G$" in words, via `g^{-1} n g \in N` | `\leq`, `\trianglelefteq`, `\lhd` |
| homomorphism | `f: (G, \circ) \to (H, \ast)` with `f(a \circ b) = f(a) \ast f(b)` | |
| isomorphic | `G \simeq H` | `\cong` (homeomorphism / CT natural bijection) |
| kernel, image | `\ker(f) \coloneqq \{g \in G \mid f(g) = e_H\}`, `\im(f)` (prints Im) | `\Im`, `\mathrm{im}` |
| cosets, quotient, index | `aH \coloneqq \{ah \mid h \in H\}`, `a + H`; `G/H`, `R/I`, `V/W`, classes `[a]`; `[G : H]` | |
| generated, presentation | `\langle a \rangle`, `\langle S \mid R \rangle` (e.g. `Z_n \coloneqq \langle a \mid a^n = e \rangle`) | |
| named groups | integers mod n `\mathbb{Z}_n`; abstract cyclic `Z_n`; `S_n, A_n, \Sym(S), \Dih(n)`; `\GL_n(\mathbb{F})`, `\GL(V)`, `\SL(V)`, `O(n), SO(n), U(n), SU(n)`; units `\mathbb{F}^\ast` | `\mathbb{Z}/n\mathbb{Z}` |
| order | `|G|`, `|a|` or `\ord(a)` | |
| actions | `\sigma: G \times S \to S`, `g \cdot x`; orbit `G \cdot x`, stabilizer `G_x` | |
| rings | `R, S, T`; ideals `I, J`; identities `0, 1` (`1_R`); `\Char(R)`; polynomial rings `R[x]`, `R[x_1, \ldots, x_n]` | |
| fields | AA: `F, K, E`; LA: `\mathbb{F}` | |
| extensions | `K/F` (also `F \subset K`, `R \hookrightarrow S`); degree `[K : F] \coloneqq \dim_F(K)`; adjoined `\mathbb{Q}[\sqrt{2}]`, `F[\alpha]` (square brackets dominate even for fields) | |
| Galois | `\Aut(K/F)` in general; Galois group `\mathcal{G}(K/F)` only when Galois; automorphisms `\sigma` | `\mathrm{Gal}` |
| identity map | algebra `\iota` (e.g. "$\iota \in \Aut(K/F)$"); CT `1_X`; LA identity matrix/map `I`, `I_n` | `\mathrm{id}` (rare) |
| modules | "left $R$-module $M$": abelian group `(M, +)` with `\cdot: R \times M \to M` | |
| vector spaces | "vector space $V$ over $\mathbb{F}$" with `+: V \times V \to V`, `\cdot: \mathbb{F} \times V \to V`; `V, W, U`; vectors plain italic `v, w, u` (or `x, y`); scalars `\lambda, \mu, c` | bold vectors in LA |
| linear maps | `A: V \to W` (newer, also for the matrix) or `T`; space of maps `\mathcal{L}(V, W)`, `\mathcal{L}(V)`; `\Hom(V,W)`, `\End(V)` in tensor contexts | `M_{m \times n}` |
| matrices | `\mathbb{F}^{m \times n}`, entries `a_{ij}`, columns `a_1, \ldots, a_n`; `pmatrix` | `bmatrix` |
| bases | `\{e_i\}`, `v_1, \ldots, v_n`, named `B_V`; coordinates `[v]_U`; coordinate map `\iota_V: V \to \mathbb{F}^n` | |
| four subspaces | `C(A), N(A), R(A), N(A^T)` (Strang) | |
| transpose, adjoint | `A^T` (vectors `x^T`); adjoint `A^\dagger` with `\langle u, A^\dagger v\rangle_U = \langle Au, v\rangle_V` | `A^\top` (only new Opt/Causal), `T^\ast` for adjoint |
| dual space | newest: `V^\dagger`, double dual `V^{\dagger\dagger}`, dual basis `\{\ell^i\}`; older `V^\ast`; annihilator `W^0` | Analysis FA uses `X^\ast` |
| inner product, norm | `\langle x, y \rangle` (linear in the **first** slot, `\overline{\langle y, x \rangle}`), subscripted `\langle\cdot,\cdot\rangle_U`; `\|v\|`, `\|\cdot\|_p`; normed space `(V, \rho)` | `(x, y)`, `\left\langle`, `\lVert` |
| orthogonal complement, sums | `W^\perp`; `U \oplus V`, `\bigoplus_{i=1}^n V_i` | |
| span, dim, det, trace | `\Span\{v_1, \ldots, v_n\}`, `\dim{V}`, `\det{A}`, `\Tr(A)`, `\rank(A)` | `\tr` |
| eigen | `Av = \lambda v`; eigenspace `E(\lambda) \coloneqq \ker(A - \lambda I)`; generalized `G(\lambda)`; Jordan block `J_i(\lambda)`; char. poly `p_A(t) \coloneqq \det{(A - tI)}` | `\det(tI - A)` |
| similarity | `B = S A S^{-1}` | |
| tensors | `V \otimes W`, `v \otimes w`, `V^{\otimes k}`, type (k,l) `\mathbb{T}^k_l(V) \coloneqq V^{\otimes k} \otimes (V^\dagger)^{\otimes l}`; Einstein `v^i e_i`; `\Sym^k(V)`, `\Lambda^k V`, `\odot`, `\wedge` | |
| representations | `\rho: \mathcal{G} \to \GL(V)`, rep `(V, \rho)`, characters `\chi_V`; Lie algebra rep `\varrho`; `\mathfrak{gl}(V)`, `\mathfrak{sl}_2 \mathbb{C}`; sl₂ irreps `\mathbf{n}` (`\mathbf{2} \otimes \mathbf{2} = \mathbf{3} \oplus \mathbf{1}`) | |
| categories | `\mathcal{C}, \mathcal{D}`; objects `X, Y, Z \in \Ob(\mathcal{C})`; morphisms `f, g, h`; `\Hom_{\mathcal{C}}(X, Y)`, `\End_{\mathcal{C}}(X)`, `\Aut_{\mathcal{C}}(X)`; identity `1_X`; `\mathcal{C}^{\mathrm{op}}`; categories bold `\mathbf{Set}, \mathbf{Grp}, \mathbf{Vect}_k, \mathbf{Top}` | |
| functors, natural transformations | `F: \mathcal{C} \to \mathcal{D}`, forgetful `U`; `\eta: F \Rightarrow G` with components `\eta_X: F(X) \to G(X)`; hom-functor `\Hom_{\mathcal{C}}(A, -)`; functor category `[\mathcal{C}, \mathcal{D}]` | |
| number theory | divides `a \mid b`, `\nmid`; `\gcd(a, b)`, `\lcm`; totient `\varphi(n)` | |

## 5. Measure theory and probability

| Concept | Write | Not / notes |
|---|---|---|
| measurable space | `(X, \Sigma)`; two spaces `(X, \Sigma_X), (Y, \Sigma_Y)` | `(X, \mathcal{A})`, `\mathcal{M}` for σ-algebras. `\mathcal{A}` = algebra / premeasure domain; `\mathcal{R}` = ring of sets |
| measure space | `(X, \Sigma, \mu)`; "The tuple $(X, \Sigma, \mu)$ is called a **measure space**." | |
| measures | `\mu`, second `\nu`; `\mu: \Sigma \to [0, +\infty]`; premeasure `\mu_0: \mathcal{A} \to [0, +\infty]`; outer `\mu^\ast: 2^X \to [0, +\infty]`; completion `\overline{\mu}`; signed parts `\nu^+, \nu^-, |\nu|` | `\mu^*` |
| Lebesgue | outer `m^\ast`, measure `m = m^\ast|_{\Sigma}`; older `(\mathbb{R}, \mathcal{L}, m)` | λ |
| Borel | `\mathcal{B}(X) \coloneqq \sigma(\mathscr{T})`, `\mathcal{B}(\mathbb{R}^n)`; PT shorthand `(\mathbb{R}, \mathcal{R})` | |
| generated σ-algebra | `\sigma(\mathcal{S})`, `\sigma(X)`, `\sigma(X_s : s \leq t)`; trace `\Sigma_A \coloneqq \{S \cap A \colon S \in \Sigma\}` | |
| products | `\Sigma_X \otimes \Sigma_Y`, `\bigotimes_i \Sigma_i`, `\mu \otimes \nu`, `\prod_i X_i`, projections `\pi_j` | `\mu \times \nu` |
| measurable map | `f: (X, \Sigma_X) \to (Y, \Sigma_Y)` with `E \in \Sigma_Y \implies f^{-1}(E) \in \Sigma_X`; "Σ_X/Σ_Y-measurable" | |
| integral | `\int_X f \, d\mu`, `\int_E f \, d\mu`; kernel style `P(x, dy)`, `\mu(dx)`; no parentheses around a sum integrand, since `\,d\mu` closes it: `\int_E |f| + 1 \,d\mu` | `\mathrm{d}`; `\int_E (|f| + 1) \,d\mu` |
| parts, simple functions | `f^+ \coloneqq \max\{0, f\}`, `f^- \coloneqq \max\{-f, 0\}`; simple `\phi = \sum_{i=1}^n a_i \chi_{A_i}` | |
| a.e. | prose "a.e." after the math; `\text{ a.e.}` in displays; `$\mu$-a.e.` | |
| abs. continuity, RN | `\mu \ll \nu`, `\mu \perp \nu`; `\nu(E) = \int_E f \, d\mu`, inline `d\nu / d\mu` | |
| L^p | `L^1(\mu)`, `L^p(\mu)`, `\|f\|_p`; probability `L^p_{\mathcal{F}}(\Omega)` | `\mathcal{L}^p` |
| probability space | `(\Omega, \mathcal{F}, \mathbb{P})`; outcomes `\omega \in \Omega`, events `A \in \mathcal{F}`; sub-σ-algebra `\mathcal{G} \subset \mathcal{F}` | `P`, `\mathbf{P}`. In the notes' LaTeX source, type `\P` (each probability note has `\renewcommand{\P}{\mathbb{P}}`); a second measure is `\mathbb{Q}` |
| probability | `\mathbb{P}(A)` (parens), `\mathbb{P}(A \mid B) = \frac{\mathbb{P}(A \cap B)}{\mathbb{P}(B)}`, `\mathbb{P}(X \in B)`, `\{X > t\}` | `\Pr`, `\mathbb{P}[\cdot]` |
| random variable | `X: (\Omega, \mathcal{F}, \mathbb{P}) \to \mathbb{R}`; letters `X, Y, Z`; preimage `X^{-1}(B) = \{\omega \in \Omega \mid X(\omega) \in B\}` | |
| law | `\mathbb{P}_X \coloneqq \mathbb{P} \circ X^{-1}` ("probability law of X"), joint `\mathbb{P}_{X, Y}` | `\mu_X`, `X_\# \mathbb{P}` |
| expectation, moments | `\mathbb{E}[X] \coloneqq \int_\Omega X \, d\mathbb{P}` (square brackets), `\mathbb{E}[|X|]`, subscripted `\mathbb{E}_\mu[f]`; `\Var[X] = \sigma_X^2`; `\Cov(X, Y)`, `\Corr(X, Y) = \rho_{X, Y}` | `E(X)`, `\mathbb{E}X` |
| conditional expectation | `\mathbb{E}[X \mid \mathcal{G}]`, `\mathbb{E}[X \mid Z] \coloneqq \mathbb{E}[X \mid \sigma(Z)]`, `\mathbb{E}[X \mid Z = z] \coloneqq g(z)`; a solution is a "version"; `\Var[X \mid Z]` | bare `|` |
| distributions | `X \sim \mathcal{N}(\mu, \sigma^2)`; upright names `\mathrm{Bernoulli}(p)`, `\mathrm{Poisson}(\lambda)`, `\mathrm{Exponential}(\lambda)`, `\mathrm{Uniform}(a, b)`, `\mathrm{Binomial}(n, p)` | |
| CDF, PDF, PMF, transforms | `F_X, f_X, p_X`; char. function `\varphi_X`, MGF `M_X`, PGF `G_X`; log-MGF `\psi_X` | `\phi_X` |
| sample mean, sums | `\overline{X}_n`, `S_n = X_1 + \ldots + X_n` | `\bar{X}` |
| convergence | `\xrightarrow{a.s.}`, `\xrightarrow{i.p.}`, `\xrightarrow{d}`; MT: "$f_n \to f$ in measure" | `\xrightarrow{p}`, `\Rightarrow` |
| a.s. | "a.s.", `\text{ a.s.}`, `\mathbb{P}\text{-a.s.}` | |
| monotone | "increasing" and "decreasing" allow equality; "strictly increasing" when it is ruled out | "nondecreasing", "nonincreasing", "weakly increasing" |
| monotone limits, min/max | `A_n \uparrow A`, `\downarrow`; `s \wedge t`, `s \vee t` | |
| processes | `\{X_t\}_{t \in T}` in definitions, `(X_t)_{t \in T}` later; state space `(S, \mathcal{S})` | |
| filtration | `\mathscr{F} = \{\mathcal{F}_t\}_{t \in T}` (script family, calligraphic members); filtered space `(\Omega, \mathcal{F}, \mathscr{F}, \mathbb{P})`; natural `\mathcal{F}_t = \sigma(X_s : s \leq t)`; adapted = "$X_t$ is $\mathcal{F}_t$-measurable" | |
| stopping times | `\tau: \Omega \to T \cup \{\infty\}`, `\{\tau \leq t\} \in \mathcal{F}_t`; stopped `X_t^\tau = X_{t \wedge \tau}`; `\mathcal{F}_\tau`; hitting times `T_y`, `\tau_B` | |
| martingale | `\mathbb{E}[X_t \mid \mathcal{F}_s] = X_s \text{ a.s.}, \quad \forall s \leq t`, with `\mathbb{E}[|X_t|] < +\infty` | |
| Markov kernels | `P: S \times \mathcal{S} \to [0, 1]`; discrete `p(x, y) \coloneqq P(x, \{y\})`; `(Pf)(x) = \int_S f(y) P(x, dy)`, `(\mu P)(A) = \int_S P(x, A) \, \mu(dx)`; semigroup `(P_t)_{t \in T}`, `P_0 = I`; start "$\mathbb{P}(\cdot \mid X_0 = x)$"; stationary `\mu` or `\pi` | `p_{ij}`, `\mathbb{P}_x`, `\mathbb{E}_x` |
| concentration | "σ²-subgaussian" (variance proxy); `\Ent[Z] \coloneqq \mathbb{E}[Z \log Z] - \mathbb{E}[Z] \log \mathbb{E}[Z]` | |

## 6. Analysis

| Concept | Write | Not / notes |
|---|---|---|
| domain | `f: E \subset \mathbb{R}^n \to \mathbb{R}^m`; `U \subset \mathbb{R}^n` when openness matters; `U \subset \mathbb{C}` open | Ω |
| vectors | plain italic `x, h, u, a`; basis `e_i`, codomain basis `e_j^\prime` | bold (only in copied Rudin exercises) |
| limits | `x_n \to x`, `\lim_{n \to \infty} x_n`, `\lim_{x \to p} f(x) = q`, `x \to p^+`; `\limsup_{n \to \infty} x_n \coloneqq \lim_{n \to \infty} \sup_{k \geq n} x_k` | |
| series | `\sum_{n=1}^\infty x_n \coloneqq \lim_{n \to \infty} s_n` with `s_n = \sum_{k=1}^n x_k` | |
| neighbourhoods | `B_\epsilon (x)`, `U_\delta (a)`, `V\big(f(a)\big)`; deleted `\mathring{U}_\delta (a)`; limit points `E^\prime`, closure `\overline{E}`, boundary `\partial E` | |
| derivative (1D) | `f^\prime (x) \coloneqq \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}`, `f^{\prime\prime}`, `f^{(k)}`; differential `df_x (h) = f^\prime (x) h`; `\frac{d}{dx}` | `f'`, `\dot{x}` (ODEs use `y^\prime` too) |
| asymptotics | `f = o(g)` as `x \to a`, `o(\|h\|)`, `O(\cdot)`; `f \sim g` | `\mathcal{O}` |
| smoothness classes | `C^k(E)`, `C^k (E; \mathbb{R})`, `C^1([a, b])`, `C^\infty` | |
| total derivative | `Df(a)`, applied `Df(a) h`; "total derivative---or Frechet derivative"; defined by `\lim_{h \to 0} \frac{\| f(a + h) - f(a) - Df(a) h \|}{\| h \|} = 0` | `Df_a`, `f^\prime(a)` for multivariable |
| partials | `\frac{\partial f_j}{\partial x_i}(a)`; newest: `\partial_{x_i} f`, iterated `\partial_{x_{i_1} \ldots x_{i_k}} f` (differentiate x_{i_1} first), `\partial^\alpha f` | `\partial_i f`, `f_x` |
| directional | `D_u f(a)`; implicit function `D_x F`, `D_y F` | |
| gradient, Jacobian, Hessian | `\nabla f(x)` (column vector; `\nabla f(a) \cdot v = Df(a) v`); Jacobian `Jf_a` (usually just Df(a) as a matrix); Hessian `Hf(a)` | |
| higher derivatives | `D^2 f(a)[h, k]`, `D^k f(a)[h_1, \ldots, h_k]`, `D^k f(a) \in \mathbb{R}^m \otimes ((\mathbb{R}^n)^\dagger)^{\otimes k}`; Taylor `P_n f_a (h) \coloneqq \sum_{k=0}^n \frac{1}{k!} D^k f(a)[h^{\otimes k}]` | |
| multi-index | `\alpha = (\alpha_1, \ldots, \alpha_n) \in \mathbb{N}^n`, `|\alpha|`, `\alpha!`, `h^\alpha` | |
| vector calculus | `\Div F \coloneqq \nabla \cdot F`, `\nabla \times F`, Laplacian `\nabla^2 f` | `\Delta f` |
| Riemann integral | `\int_a^b f` (stated preference: no dx); class `\mathcal{R}([a, b])`, Stieltjes `\mathcal{R}([a, b], \varphi)` | |
| partitions, sums | `P = \{x_0, \ldots, x_n\}`, `a = x_0 \leq \ldots \leq x_n = b`; Darboux `U(P, f)`, `L(P, f)`; Riemann sum `S(f, P, \xi)`; mesh `\lambda(P)`; refinement `P^\ast`; `\overline{\int_a^b} f \coloneqq \inf_P U(P, f)` | |
| multivariable integrals | box `B = \prod_i [a_i, b_i]`, `\iint_D`; curves `\gamma: [a, b] \to \mathbb{R}^n`, `\int_C F \cdot d\gamma`; complex `\int_\gamma f(z) \,dz` | |
| uniform convergence | "$f_n \to f$ uniformly on $E$", i.e. `\lim_{n \to \infty} \sup_{x \in E} |f_n (x) - f(x)| = 0` | `\rightrightarrows` |
| norms, normed spaces | `\|x\|`, `(X, \|\cdot\|_X)`, `\|Av\|_Y \leq c \|v\|_X`, `\|T\|_{\mathrm{op}}` | `\lVert`, `\Vert` |
| function spaces | `L^p (X, \mu)`, `\|f\|_p \coloneqq \bigg( \int_X |f|^p \, d\mu \bigg)^{1/p}`, `\|f\|_\infty`; `\ell^p`; `C_\infty (X)`; bounded operators `\mathcal{L}(X, Y)`; dual `X^\ast`; conjugate exponent `q = \frac{p}{p-1}` | |
| weak convergence, inner product | `f_n \rightharpoonup f`; `\langle x, y \rangle` | |
| complex | `z = x + iy`, conjugate `\overline{z}`, `\text{Re}\,z`, `\text{Im}\,z`, `|z|`, polar `(r, \varphi)`, `e^{i\varphi}`; holomorphic functions `O(U)`; `f^\prime (p) \coloneqq \lim_{z \to p} \frac{f(z) - f(p)}{z - p}` | `\Re`, `\mathcal{O}(U)` |
| logs | `\ln` in analysis | stats and ML use `\log` |

## 7. Statistics and machine learning

Two registers. **Theory** (learning and decision theory, frequentist, causal, optimization): plain letters, measure-theoretic tuples, `\colon`, `\subseteq`. **Old ML** (NNs, LinReg, LinClass, VAE, Bayesian): bold vectors, `x^{(i)}`, `\mathcal{X}` as spaces. Use theory notation for theory questions and ML notation for architectures and derivations like backprop.

| Concept | Write | Not / notes |
|---|---|---|
| statistical model | `(X, \mathcal{A}, \mathcal{P})`, `\mathcal{P} = \{\mathbb{P}_\theta \colon \theta \in \Theta\}`, `\theta \mapsto \mathbb{P}_\theta`; true `\theta_0` | |
| all probability measures | `\mathscr{P}(Z)`, with a model `\mathcal{P} \subseteq \mathscr{P}(Z)` | |
| learning problem | `(X, Y, \ell)` with `Z = X \times Y`, σ-algebras `\mathcal{X}, \mathcal{Y}`, `\mathcal{X} \otimes \mathcal{Y}`; "Let $(X, Y, \ell)$ be a learning problem" | In theory, `\mathcal{X}` is a σ-algebra, not the input space |
| hypotheses | `h \in \mathcal{H} \subseteq \mathcal{M}(X, Y)` (measurable maps); Bayes predictor `h^\ast`; algorithm `A = (A_n)_{n \geq 1}`, `A_n: Z^n \times U \to \mathcal{M}(X, Y)` | Old ML: `f`, `\hat{f}`, `f_\theta` |
| data | theory `D^n = \{(x_1, y_1), \ldots, (x_n, y_n)\} \in Z^n`, law `\mathbb{P}^{\otimes n}`, empirical `\mathbb{P}_{D^n} = \frac{1}{n}\sum_i \delta_{(x_i, y_i)}`; ML `\mathcal{D} = \{(x^{(i)}, y^{(i)})\}_{i=1}^n`; random sample `X_1, \ldots, X_n \overset{\text{iid}}{\sim} \mathbb{P}` | |
| sizes | n samples, d features; design matrix `X \in \mathbb{R}^{n \times d}` (rows `x^{(i)}`), response `Y` | p for dimension; N (only Bishop-style MLP and Bayesian) |
| internal randomness | `(U, \mathcal{U}, \lambda)`, `\varphi(x, u)`, `\mathbb{P}^{\otimes n} \otimes \lambda` | |
| loss | learning `\ell: Y \times Y \to [0, +\infty]`, `\ell\big(h(x), y\big)` (**prediction first**); decision `L: \mathcal{P} \times D \to [0, +\infty]`, `L(\theta, a)` | Old ML `L(y, \hat{y})` (truth first) |
| risk | theory `R_{\mathbb{P}}(h) \coloneqq \int_{X \times Y} \ell\big(h(x), y\big) \, \mathbb{P}\big(d(x, y)\big)`; empirical `R_{D^n}(h) \coloneqq \frac{1}{n}\sum_{i=1}^n \ell\big(h(x_i), y_i\big)`; best in class `R^\ast_{\mathbb{P}}(\mathcal{H}) \coloneqq \inf_{h \in \mathcal{H}} R_{\mathbb{P}}(h)`; Bayes `R^{\mathrm{Bayes}}_{\mathbb{P}}`; conditional `\rho_{\mathbb{P}}(x, \hat{y})`; decision-theoretic `r(\theta, \varphi) \coloneqq \int_X L(\theta, \varphi(x)) \, d\mathbb{P}_\theta` | Old ML: `R(f) = \mathbb{E}_{x, y}[\ldots]`, `\hat{R}(f)`; never `R_{emp}` |
| decision problem | `(\mathcal{P}, D, L)`, decision space `(D, \mathcal{D})`, rule `\varphi: (X, \mathcal{A}) \to (D, \mathcal{D})`, set of rules `\Phi` | |
| estimators | statistic `T: (X, \mathcal{A}) \to (E, \mathcal{E})`, estimand `\psi: \mathcal{P} \to D`, `\mathbb{P}^T \coloneqq \mathbb{P} \circ T^{-1}`; `\mathrm{Bias}_{\mathbb{P}}(T) \coloneqq \mathbb{E}_{\mathbb{P}}[T] - \psi(\mathbb{P})`, `\mathrm{Var}_{\mathbb{P}}(T)`; `\hat{\theta}, \hat{\beta}`, causal `\hat\psi_n`; `\overline{x}_n`, `\widehat{\sigma}^2_n` | |
| densities, likelihood | `p_\theta = \frac{d\mathbb{P}_\theta}{d\mu}`, `p_\theta(x)`; `\mathrm{lik}_x(\theta) = p_\theta(x)` | `L(\theta)`, `\ell(\theta)` for likelihood; `p(x; \theta)` |
| expectation | `\mathbb{E}_{\mathbb{P}}[T]`, `\mathbb{E}_{x, y}[\cdot]`, `\mathbb{E}_{q_\phi(z \mid x)}[\cdot]` (subscript names the measure or the variables) | |
| regression | `y = \beta^T x + \epsilon`, `\beta = (b, w)`; `\hat{\beta} = (X^T X)^{-1} X^T Y`, `\|Y - X\beta\|^2` | |
| transpose | `^T` | `^\top` (only Optimization and Causal) |
| Gaussian, distributions | `\mathcal{N}(\mu, \sigma^2)`, `\mathcal{N}(0, I)`; `Y \mid X = x \sim \mathrm{Bernoulli}(f(x))` | |
| indicator, ones | `\mathbbm{1}\{x \in A\}`, `\mathbbm{1}_A`; ones vector `\mathbf{1}` | |
| information theory | entropy `H(X)`, `H_{\mathbf{P}}(X) \coloneqq -\sum_a \mathbf{P}_X(\{a\}) \log \mathbf{P}_X(\{a\})`; KL `D(\mathbf{P} \,\|\, \mathbf{Q})` (theory) or `\mathrm{KL}(q \,\|\, p)` (ML); MI `I(X; Y)`, `I(X; Y \mid Z)`; bold `\mathbf{P}, \mathbf{Q}` here only | `D_{KL}` |
| optimization | iterate `w_k`, `w_{k+1} = w_k - \eta_k \nabla f(w_k)`; step size `\eta`; optimum `f^\ast`; "$L$-smooth", "$\mu$-strongly convex"; `\nabla_\theta`, `\nabla^2 f`; subdifferential `\partial f(x)`; criterion `\mathcal{L}`; `\dom(f)`, `\prox`; pseudocode `\gets` | `x_k`, `\theta_t`, `\alpha` |
| neural nets | layers in square brackets: `a^{[0]} = \mathbf{x}`, `z^{[l]} = W^{[l]} a^{[l-1]} + b^{[l]}`, `a^{[l]} = \sigma(z^{[l]})`; width `N^{[l]}`; weight `w_{ji}^{[l]}`; error `\delta_j^{[l]}`; `h_\theta(\mathbf{x}) \coloneqq \sigma^{[L]} \circ W^{[L]} \circ \cdots \circ \sigma^{[1]} \circ W^{[1]}(\mathbf{x})`; `\odot`; activations written generically `\sigma(\cdot)`, `\mathrm{ReLU}`, `\mathrm{softmax}` | |
| bold (old ML only) | `\mathbf{x}, \mathbf{W}, \mathbf{h}`; Greek `\boldsymbol{\theta}, \boldsymbol{\mu}, \boldsymbol{\Sigma}, \boldsymbol{\delta}` | `\mathbf{\theta}` |
| VAE | encoder `q_\phi(z \mid x)`, decoder `p_\theta(x \mid z)`, prior `p(z)`; `\elbo(x, \phi, \theta)`; reparameterization `g_\phi`, `\mathbb{E}_{p(\epsilon)}` | |
| Bayesian | `p(\theta \mid \mathcal{D}) = \frac{p(\mathcal{D} \mid \theta)\, p(\theta)}{p(\mathcal{D})}` | |
| causal | SCM `M`, variables `V = (V_1, \ldots, V_d)`, noise `U`, causal model `\mathfrak{M}`; `\operatorname{do}(A = a)`, `M_{\operatorname{do}(A = a)}`; parents `\mathrm{pa}_j`; treatment A, outcome Y, confounders X; potential outcome `V(a)`; outcome regression `Q(a, x)`; propensity `g(x) \coloneqq \mathbb{P}(A = 1 \mid X = x)` | |

## 8. Computer science

| Concept | Write | Not / notes |
|---|---|---|
| asymptotics | `f = O(g)` (plain O, with "="; the notes footnote that ∈ is more accurate), `\Theta(g)`, `\Omega(g)`; `O(n \log{n})`; `\mathrm{poly}(n)` | `\mathcal{O}`, `f \in O(g)`, `\lg` |
| runtime | `T(n)`, recurrence `T(n) = a T(n/b) + O(n^c)` | |
| graphs | `G = (V, E)` (DSA also writes `G(V, E)`); `n = |V|`, m edges, `O(n + m)`; directed edge `u \to v`, undirected `\{u, v\}`, pair `(u, v)`; weights as lengths `l_{uv}`; distances `d[v]`, predecessor `\pi[v]`; Bellman `d[v] = \min_w \{ d[w] + l_{wv} \}`; path `s \mapsto v` | `w(u, v)`, `\delta(s, v)`, `\mathrm{dist}` |
| cuts, flows | `(S, V \setminus S)`, `V = S \sqcup T`; capacity `C(u \to v)`, flow `f(u \to v)`, residual `G_f`, max flow `f^\ast` | |
| arrays, pseudocode | math arrays 1-indexed `A[i]`, `A[1..n]`; Python in `\texttt{}` 0-indexed; `\gets`; CamelCase procedure names; comments on most lines | |
| complexity classes | `\mathbf{P}`, `\mathbf{NP}`, `\mathbf{BPP}` in math, **NP** in prose; problems in math italic `CLIQUE`, `HALT`; reductions `F \leq_p G` | `\mathsf{NP}` |
| strings, languages | alphabet `\Sigma`, `\Sigma^\ast \coloneqq \bigcup_{n=0}^\infty \Sigma^n`, empty string `\epsilon`, `L \subset \Sigma^\ast`; binary strings `\{0,1\}^\ast` | `\varepsilon`, `\lambda` |
| automata, grammars | DFA/NFA `M = (Q, \Sigma, \delta, q_0, F)`, `\delta: Q \times \Sigma \to Q`; grammar `G = (V, \Sigma, R, S)`, `A \to \alpha`, derivation `\Rightarrow`, `\overset{\ast}{\Rightarrow}`; `L(G)`, `L(M)` | |
| Turing machines | Barak-style `\delta_M: [k] \times \Sigma \to [k] \times \Sigma \times \{\mathsf{L, R, S, H}\}`, output `M(x)` | 7-tuple |
| logic, circuits | `\land, \lor, \neg` (SAT, CNF `\phi = C_1 \land \cdots \land C_m`); gates `\AND(a, b)` upright; negation `\overline{x}`; XOR `\oplus` | |
| databases | `\sigma_p (R)`, `\pi_L (R)`, `\rho_S (R)`, `R \bowtie_p S = \sigma_p (R \times S)`, difference `R - S`; attributes `\mathbf{A}`; FD `\mathbf{a} \mapsto \mathbf{b}`; null `\omega`; I/O `B(R)`, memory M, `|R|` tuples | |
| quantum | `\ket{\psi} = \alpha \ket{0} + \beta \ket{1}`; `\braket{a}{b}`; expectation written out `\langle \psi | M | \psi \rangle`; density `\rho = \sum_i p_i \ket{\psi_i}\bra{\psi_i}`, `\mathrm{Tr}_B(\rho_{AB})`; `U^\dagger`; observables `\hat{M}`; `\mathbb{P}(\cdot)` | `\Pr` |
| encodings | `E: X \to \{0,1\}^\ast`, decoding D with `(D \circ E)(o) = o`; literals `\texttt{0x1F}`, `0b1011` | `(1011)_2` |
| code in prose | `\texttt{identifier}` for every identifier, command, register and keystroke | |

## 9. Writing these in Markdown and the terminal

The user's macros don't exist in Markdown renderers (KaTeX/MathJax) or in the terminal. Translate them, keeping the same visual result:

| Notes macro | Markdown (`$…$`) | Terminal (Unicode) |
|---|---|---|
| `\T`, `\B`, `\U` (PST) | `\mathscr{T}`, `\mathscr{B}`, `\mathscr{U}` | 𝒯, ℬ, 𝒰 |
| `\argmin`, `\argmax` | `\operatorname*{arg\,min}` | arg min |
| `\Var`, `\Cov`, `\Corr`, `\Tr`, `\Span`, `\rank`, `\Sym`, `\Hom`, `\End`, `\Aut`, `\GL`, `\Lip`, `\TV`, `\elbo`, `\dom`, `\prox` | `\operatorname{Var}` etc. (`\elbo` → `\operatorname{ELBO}`) | Var, Tr, … |
| `\im` | `\operatorname{Im}` | Im |
| `\Char`, `\ord`, `\sign` | `\operatorname{char}`, `\operatorname{ord}`, `\operatorname{sgn}` | |
| `\iidsim` | `\overset{\text{iid}}{\sim}` | ~iid |
| `\indep` | `\perp\!\!\!\perp` | ⫫ |
| `\mathbbm{1}` | `\mathbb{1}` (closest renderable; KaTeX lacks bbm) | 𝟙 |
| `\ket{\psi}`, `\bra`, `\braket{a}{b}` | `\left\lvert \psi \right\rangle`, `\langle a \mid b \rangle` | \|ψ⟩, ⟨a\|b⟩ |
| `\Bernoulli(p)` etc. | `\mathrm{Bernoulli}(p)` | Bernoulli(p) |
| `\coloneqq` | `\coloneqq` (supported) | ≔ |
| `\Tilde{f}` | `\tilde{f}` | f̃ |
| `\doop` | `\operatorname{do}` | do |
| `\AND(a,b)` | `\operatorname{AND}(a, b)` | AND(a, b) |

In the terminal, keep the same symbols in Unicode: `f: E ⊂ ℝⁿ → ℝᵐ`, `(X, Σ, μ)`, `(Ω, 𝓕, ℙ)`, `𝔼[X ∣ 𝒢]`, `(X, 𝒯)`, `G ≃ H`, `X ≅ Y`, `‖x‖`, `f′(x)`, `x*`, `A ⊂ B` (meaning ⊆).

## 10. LaTeX source conventions

How the notes' `.tex` source is written, beyond symbol choice. Every notes skill follows these: `write-notes` writes to them, `clean-notes` enforces them (both in `~/mbahng-com/.claude/skills/`) (its script and findings refer to the item numbers below, so keep the numbering stable and append new items at the end).

1. **Every box, figure and table has a label**, on the line after `\begin{...}[Title]`, or after the caption for figures and tables. `proof` and `solution` have none, since they belong to the box above.
2. **Prefixes:** `def:`; `thm:` for theorem, lemma, corollary, proposition and axiom; `ex:` for example and exercise; `fig:`, `tab:`, `alg:`, `code:`, `qst:` (question), `heur:`. Any other custom box uses its environment name.
3. **Labels are kebab-case** and come from the title: `\begin{theorem}[Some Named Result]` gets `thm:some-named-result`. A repeated name gets `-2`.
4. **References are `\hyperref[label]{words}`**, where the words say what the target is. No `\ref`, `\eqref`, or typed numbers. **The target must define the concept the words refer to in context, not just a box whose title shares a word.** Check this for every link on a line you edit or audit, including links already there: "$f$ is \hyperref[pst-def:bounded-set]{bounded}" sent a bounded *function* to Bounded Set. If no note defines the concept, leave the word unlinked and propose a definition in its home note.
5. **Point to the named box, not to an equation.** Link an equation only if no box states the fact, and still in words.
6. **Indentation doesn't mix tabs and spaces.** Mixed files become 2 spaces. Files that only use tabs are left alone. Trailing spaces at the end of a line don't matter: never strip, flag or report them.
7. **Quotes are ` ``...'' `**, never `"..."`, outside code, TikZ and tikz-cd.
8. **Proof directions are `$(\Rightarrow)$` and `$(\Leftarrow)$`**, and `(i) $\Rightarrow$ (ii)` between listed statements. Not `\rightarrow`, `\implies`, or `($\Rightarrow$)`. This is only for direction labels: functions keep `\to`, and implications inside a sentence keep `\implies`.
9. **Operators use their macro:** `\Var`, `\Cov`, `\Corr`, `\Tr`, `\argmin`, `\argmax`, `\rank`, `\Span`, `\im`, `\ker`, `\det`, `\dim`, not `\mathrm{Var}`, `\operatorname{Var}` or `\text{Var}`. Expectation is `\mathbb{E}`. A probability measure is `\P`, not `\mathbb{P}` or `\mathbf{P}`, with `\renewcommand{\P}{\mathbb{P}}` in the preamble (`\P` is LaTeX's ¶ otherwise); a second measure is `\mathbb{Q}`. Keep `\mathbb{P}` for projective space and the primes, and `\mathbf{P}` for matrices and the complexity class. The script doesn't convert these.
10. **"Increasing" allows equality** ($x < y \implies f(x) \leq f(y)$), and so does "decreasing". Never write "nondecreasing", "nonincreasing" or "weakly increasing". When equality is ruled out, write "strictly increasing" or "strictly decreasing". The same goes for sequences and for labels.
11. **Delimiters are sized by hand:** `\big(`, `\Big(`, `\bigg(`, growing outward, and the same for brackets, braces and bars. Never write `\left(`, `\right)` or `\middle|`. If a line you are editing has them, replace the pair with the smallest size that covers its contents.
12. **Use the note's own environments and macros.** Each note's `paper.tex` preamble defines its boxes (`definition`, `theorem`, `lemma`, `example`, `exercise`, `question`, `code`, `proof`, `solution`, …), macros and `\DeclareMathOperator`s. Use only what exists; to add an operator, copy the `\DeclareMathOperator` line another note uses.
13. **Cross-note links use the `\externaldocument` prefix:** a label `def:<label>` in the note declared as `\externaldocument[<prefix>-]{../<Other_Note>/paper}[https://mbahng.com/<Subject>/<Other_Note>/paper.pdf]` is linked as `\hyperref[<prefix>-def:<label>]{<words>}`. If the prefix isn't declared, add a line in the same format as the note's existing ones.
14. **Link at first use** in each box or paragraph, with words that read correctly when printed without links. Never define something a second time when another box (in any note) already defines it; link it.
15. **Layout:** the body of a `\section`/`\subsection` is indented 2 spaces, and nested environments add 2 more. One paragraph per line; never hard-wrap. Displays use `equation` / `align`.
