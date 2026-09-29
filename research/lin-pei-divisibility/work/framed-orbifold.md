# Framed involution reduction

This note reconstructs the lattice reduction for an arbitrary given holomorphic framed VOA from explicit primary-source extension theorems. It applies to the exact strongly rational class in [the problem](../input/problem.md). The chain below is a chain of actual VOAs; the subsequent arithmetic transfer question is stated separately.

## Primary input

The source is Lam–Yamauchi, [*On the structure of framed vertex operator algebras and their pointwise frame stabilizers*, arXiv:math/0605176v3](https://arxiv.org/abs/math/0605176v3), using the theorem numbering in that version, dated 2010-02-09.

* Section 3 identifies the structure codes \((C,D)\), the code subalgebra \(V_C\), and the action \(\tau_\delta|_{V^\alpha}=(-1)^{\langle\delta,\alpha\rangle}\). It also proves self-contragredience from \(L(1)V_1=0\).
* Theorem 5.6 says \(V=\bigoplus_{\alpha\in D}V^\alpha\) is a simple-current extension of \(V_C\).
* Corollary 5.10 identifies holomorphicity with \(C=D^\perp\).
* Lemma 4.12 says the code-coset module \(J_\delta=M_C(0,\delta)\) acts by fusion on each sector and changes its top conformal weight, modulo integers, by \(\langle\delta,\delta+\alpha\rangle/2\).
* Corollary 5.8 constructs the induced twisted module from a code-VOA module.
* Theorem 5.12 says that, for a framed VOA of structure codes \((C,D_0)\) and an even code \(C\subset E\subset D_0^\perp\), induction from \(V_C\) to \(V_E\) gives a framed VOA of structure codes \((E,D_0)\).
* Proposition 2.3 gives rationality and \(C_2\)-cofiniteness of the relevant simple-current extensions, and uniqueness when their constituent modules are fixed.

The endpoint uses Dong–Griess–Höhn, [*Framed vertex operator algebras, codes and the moonshine module*, arXiv:q-alg/9707008](https://arxiv.org/abs/q-alg/9707008), the proposition on code VOAs immediately before their proof of \(D=C^\perp\). Its proof identifies the code VOA of the even-weight code of length \(N\) with the level-one affine VOA of type \(D_{N/2}\). The rank-one lattice realization of a pair of Ising factors is also given explicitly in their Lemma 3.1.

## One reduction step

Let \(V\) be the given holomorphic framed VOA of central charge \(24n\), with frame length \(N=48n\) and structure codes \(C=D^\perp\). Since \(C\) is even, the all-one word \(\mathbf1\) lies in \(D\). Suppose \(\dim D>1\). Choose an even word \(\delta\notin C\), and put

\[
g=\tau_\delta,
\qquad D_0=D\cap\delta^\perp,
\qquad D_1=D\setminus D_0,
\qquad E=C+\langle\delta\rangle.
\]

Such a word exists because \(C\) is a proper subcode of \(\mathbf1^\perp\). It can even be chosen to have weight two: the words \(e_i+e_j\) generate the even-weight code. Thus the reduction may use products of two frame Miyamoto involutions. The automorphism \(g\) is nontrivial, and \(\dim D_0=\dim D-1\). Since \(\delta\) is even, \(\mathbf1\in D_0\), and

\[
E=D_0^\perp.
\tag{1}
\]

The actual fixed-point subalgebra is

\[
A=V^g=\bigoplus_{\alpha\in D_0}V^\alpha.
\]

It is framed with structure codes \((C,D_0)\). Apply Theorem 5.12 to this particular algebra \(A\) and the even code \(E\). The resulting VOA is

\[
W=\operatorname{Ind}_{V_C}^{V_E}A
=\bigoplus_{\alpha\in D_0}
\left(V^\alpha\oplus J_\delta\boxtimes_{V_C}V^\alpha\right).
\tag{2}
\]

Its structure codes are \((E,D_0)\), so (1) and Corollary 5.10 prove that it is holomorphic. This step retains the actual constituent modules of the starting \(V\); it does not replace \(V\) by some unrelated VOA having the same codes.

For an explicit check that the given algebra \(A\) embeds with its original products, one can apply Theorem 2.7 to the pair of existing simple-current extensions \(A\) and \(V_E\) of \(V_C\). Their common extension has constituents \(J_\delta^\varepsilon\boxtimes V^\alpha\), \(\varepsilon\in\mathbb F_2\), \(\alpha\in D_0\). These modules are pairwise inequivalent: different \(\alpha\) have different supports, and an equality after toggling \(\varepsilon\) would imply \(J_\delta\cong V_C\), contrary to \(\delta\notin C\). Lemma 4.12 gives their integral conformal weights. The theorem therefore extends the actual algebra structures on both \(A\) and \(V_E\), yielding exactly (2).

## Twisted sector and hypothesis

Corollary 5.8 induces the code-coset module to

\[
B=V\boxtimes_{V_C}J_\delta
=\bigoplus_{\alpha\in D}
J_\delta\boxtimes_{V_C}V^\alpha.
\tag{3}
\]

Lemma 4.12 and evenness of \(\delta\) show that the summand indexed by \(\alpha\) has conformal weights in

\[
\mathbb Z+\frac{\langle\delta,\alpha\rangle}{2}.
\tag{4}
\]

Thus the twisting automorphism in Corollary 5.8 is exactly \(g=\tau_\delta\). Write \(B=B_0\oplus B_1\), according as \(\alpha\in D_0\) or \(D_1\). The former has integral weights and the latter half-integral weights. In particular the involution has type zero: its twisted conformal weight lies in \(\frac12\mathbb Z\), giving type \(4\rho\equiv0\pmod2\). Equation (2) is precisely the ordinary orbifold extension

\[
W=A\oplus B_0.
\tag{5}
\]

All Ising tensor factors have nonnegative conformal weights. A state of conformal weight zero must have no \(1/16\) labels and only vacuum factors. In (3), the sole possible sector with no \(1/16\) labels is \(J_\delta\), whose coset does not contain the zero codeword because \(\delta\notin C\). Therefore \(B\) has strictly positive lowest conformal weight. The extension \(W\) has one-dimensional weight zero and no negative weight. Simplicity is part of the framed-VOA extension theorem; rationality and \(C_2\)-cofiniteness follow from Proposition 2.3; self-contragredience follows from the frame argument in Section 3. Its central charge remains \(N/2=24n\). Consequently every intermediate \(W\) satisfies all hypotheses of the problem.

This step is reversible. The four irreducible simple-current \(A\)-modules are \(A,V^-:=\bigoplus_{D_1}V^\alpha,B_0,B_1\). Their conformal weights are integral for the first three and half-integral for \(B_1\), and fusion gives \(B_0\boxtimes_A V^-=B_1\). The involution of \(W=A\oplus B_0\) acting as \(+1\) on \(A\) and \(-1\) on \(B_0\) has twisted module \(V^-\oplus B_1\); extending by its integral part recovers the original \(V=A\oplus V^-\). This also follows directly from the simple-current induction theorem, without identifying different VOAs merely by their characters.

The four-module assertion can be checked within the same source. An irreducible \(V_C\)-module has support \(\beta\in C^\perp=D\). Fusing it with the actual simple current \(V^\beta\) reduces to a support-zero module, so it has the form \(J_\lambda\boxtimes V^\beta\). Its induction to \(A\) is untwisted exactly when \(\lambda\in D_0^\perp=E\). There are two choices of \(\lambda\) modulo \(C\) and two choices of \(\beta\) modulo \(D_0\), giving the four modules just listed. The fusion assertions follow from Proposition 2.5, and Theorem 2.4 applied to \(A\subset W\) supplies the reverse twisted module because \(V^-\) and \(B_1\) have conformal weights differing by a half-integer.

## Lattice endpoint

Iteration decreases \(\dim D\) by one until \(D=\langle\mathbf1\rangle\) and \(C=\mathbf1^\perp=\operatorname{Even}_N\). At that point the code subalgebra is the level-one affine VOA of type \(D_{N/2}\), equivalently the root-lattice VOA \(V_{D_{N/2}}\). Its four irreducible modules are the vacuum, vector, and two spinor modules. The nontrivial all-\(1/16\) sector is one spinor module; the vector module has half-integral weight and no \(1/16\) support. Since \(N/2=24n\), the spinor weight is \(N/16=3n\), an integer. The extension by either spinor is the even unimodular lattice VOA \(V_{D_{24n}^{+}}\); the two spinor choices are interchanged by a lattice isometry, and uniqueness of the simple-current extension identifies the VOA structures.

Hence every given holomorphic framed VOA in the problem lies in a reversible chain of \(\dim D-1\) ordinary internal type-zero involution orbifolds connecting it to \(V_{D_{24n}^{+}}\). The automorphisms belong to the successive intermediate VOAs. This statement does not assert one elementary abelian group action on the initial lattice VOA.

## Arithmetic target

For one step, let

\[
d=\dim V_n,
\qquad e_\delta=\dim(V^-)_n
=\sum_{\alpha\in D_1}\dim(V^\alpha)_n,
\qquad d'=\dim W_n.
\]

The independently audited [internal-involution calculation](involution-route.md) gives

\[
d'\equiv2d-3e_\delta\pmod{24}.
\tag{6}
\]

Modulo three this is \(d'\equiv-d\pmod3\), so divisibility by three transfers in both directions. The lattice endpoint has constant coefficient divisible by 24. Consequently the chain proves

\[
\boxed{3\mid\dim V_n\quad\text{for every holomorphic framed }V\text{ of central charge }24n.}
\tag{7}
\]

This is stronger than the 3-primary part of Lin–Pei when \(3\mid n\), since that part imposes no condition there. The independent Ising-trace argument gives another proof that does not require the orbifold chain.

Transfer from \(V\) to \(W\), assuming the target already holds for \(V\), would follow if the chosen steps obey

\[
2^{\max(0,2-v_2(n))}\mid e_\delta.
\tag{8}
\]

This is a condition on actual code sectors. It is not implied by the fact that the group has order two. The exact multiplicity from [the framed note](framed-route.md) is

\[
m_\alpha=2^{\dim C_\alpha-|\alpha|/2}.
\]

Only supports with \(|\alpha|\le16n\) can contribute at conformal weight \(n\). Let \(a=\max(0,2-v_2(n))\), and let \(D_{\mathrm{bad}}\) be spanned by \(\mathbf1\) and those \(\alpha\in D\) satisfying \(|\alpha|\le16n\) and \(\dim C_\alpha-|\alpha|/2<a\). If \(D_{\mathrm{bad}}\ne D\), choose \(\delta\in D_{\mathrm{bad}}^\perp\setminus D^\perp\). This \(\delta\) is even, and every sector in \(D_1\) that can contribute at grade \(n\) has multiplicity divisible by \(2^a\); hence (8) holds. This supplies a sufficient choice criterion for forward transfer in a reduction step. It does not yet show that an entire reduction chain can be chosen this way: the unresolved case for that criterion is when these low-multiplicity supports together with \(\mathbf1\) span \(D\).

There is also an essential direction issue. The proven endpoint is at the end of the reduction, so a proof starting with its lattice divisibility must transfer in the reverse direction. The negative eigenspace of the reverse involution is \(B_0\), not \(V^-\). Setting \(\widetilde e_\delta=\dim(B_0)_n\), one has

\[
\widetilde e_\delta=d'-d+e_\delta,
\qquad d\equiv2d'-3\widetilde e_\delta\pmod{24}.
\]

Thus the needed reverse condition is \(2^a\mid\widetilde e_\delta\). The forward criterion does not establish this: multiplication by two cannot be canceled in a congruence modulo \(2^a\). A reverse-sector analysis must include the actual code-coset module \(J_\delta\) in \(B_0\), as well as the fused sectors indexed by nonzero \(\alpha\in D_0\).

## Independent verification

The `framed_chain_review` agent read the complete entry and problem and independently checked the two primary TeX sources. Its audit passed on 2026-09-29: actual containment of the starting fixed algebra, type-zero grading and positivity, every strong-rationality hypothesis, reversibility, and the specific lattice endpoint were verified. It independently identified the arithmetic direction issue; the distinction between the forward and reverse eigenspaces is included above. The mod-three transfer also uses the separate independently audited proof in [involution-route.md](involution-route.md). No full 2-primary result for arbitrary framed VOAs is asserted.
