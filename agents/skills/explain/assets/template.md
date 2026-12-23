# <Topic>

<!--
Layout for a written explanation. Delete these comments. Keep only the sections the topic needs; reorder when the material demands it (e.g. a failing example before the definition that names it). Number boxes within the file: Definition 1, Theorem 2, Example 3, … (one shared counter is fine). Math: $…$ inline, $$…$$ display. Footnotes: [^1].
Box convention (stands in for the notes' tcolorboxes): a blockquote whose first line is the bold title.
-->

<Opening prose, 1–3 paragraphs: what we already know, what goes wrong or what we want, and the question this answers. If the user's notes cover a prerequisite, point to it: "Recall the definition of a σ-algebra (see `Math/Measure_Theory/sec/measures.tex`)." End with something like "This motivates the following definition.">

> **Definition 1 (<Title Case Name>).** Let … We say that … is **<term>** if it satisfies the following.
> 1. *<Label>*. …
> 2. *<Label>*. …
>
> $$ <symbol> \coloneqq <formula> $$

<"Note that…" remark: reduction to a familiar case, a look-alike that differs, a converse that fails.>

> **Example 2 (<Name>).** <Concrete instance, worked step by step.> <One-sentence moral.>

<Bridge sentence: "Therefore, we have the following." / "It turns out that…">

> **Theorem 3 (<Name stating the claim>).** Let … Then
> $$ … $$

> *Proof.* <Opener: "It suffices to show…" / "We proceed in two steps." / "Listed.">
> 1. *<Step name>*. …
>    $$\begin{aligned} A &= B && \text{(<reason>)} \\ &\leq C && \text{(<reason>)} \end{aligned}$$
> 2. *<Step name>*. … Therefore, … ∎

<Interpretation tying back to the opening question: "Therefore, we can interpret … as …".>

> **Example 4 (<Hypothesis X Is Necessary>).** <Counterexample when a hypothesis is dropped.> So we *need* X.

<!-- For code walkthroughs, use this instead of / alongside the math boxes: -->

**Code**
```python
x = [1, 2, 3]
y = x
y.append(4)
print(x)  # [1, 2, 3, 4]
```

1. In line 2, `y` is bound to the same list object as `x`; nothing is copied.
2. So `append` mutates the one shared object, and `x` sees the change.

<"Really just" reduction in one sentence. End on the last example or a forward pointer; no summary section.>

[^1]: <Aside, caveat, alternative convention, or source.>
