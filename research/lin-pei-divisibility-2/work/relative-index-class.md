# Relative index class in every degree

Research date: 2026-10-22. This note constructs the geometric test required by the [secondary-index route](secondary-net-index.md) in every degree, with an even integral-series ambiguity that does not affect the desired integrality obstruction. The construction uses established topology and a new spin-null lifting deduction. It does not construct a field-theoretic integral pairing for an arbitrary VOA or conformal net.

## Image theorem

For \(n\ge1\), put

\[
d=48n-20,\qquad m=2n-1,\qquad
g=\gcd(24,2n),\qquad a=\frac{24}{g}.
\tag{1}
\]

Use the complex-index normalization of the relative Witten genus, so the genus of the relative disk \(u=[D^4,S^3_{\mathrm{Lie}}]\) is \(E_2/12\). In degree \(d\equiv4\pmod8\), the complexification of the integral \(KO\) coefficient group is \(2\mathbb Z\). Define

\[
\mathcal Q_n=
\frac{\mathbb Q((q))}
{\mathrm{MF}^{!}_{24n-10,\mathbb Q}+2\mathbb Z((q))}.
\tag{2}
\]

Here modular forms are weakly holomorphic for \(\mathrm{SL}_2(\mathbb Z)\). All representatives used in the construction have bounded denominators; no claim depends on a distinction between conventions for rational Laurent-series completions.

**Theorem.** The image of

\[
\operatorname{Wit}_{\mathrm{rel}}:
\pi_d(M\mathrm{Spin}/M\mathrm{String})\longrightarrow\mathcal Q_n
\tag{3}
\]

is the cyclic group

\[
\left\langle\left[\frac g{12}E_2\Delta^{2n-1}\right]\right\rangle
=
\left\langle\left[\frac n6E_2\Delta^{2n-1}\right]\right\rangle
\cong\mathbb Z/a.
\tag{4}
\]

In particular, for every \(n\), there is an actual relative spin/string bordism class \(y_n\) such that

\[
\operatorname{Wit}_{\mathrm{rel}}(y_n)
=\frac n6E_2\Delta^{2n-1}+F_n+2H_n,
\quad
F_n\in\mathrm{MF}^{!}_{24n-10,\mathbb Q},
\quad H_n\in\mathbb Z((q)).
\tag{5}
\]

Equality in (5) means that representatives of the relative genus and the modular ambiguity can be chosen to satisfy it. The stronger assertion with \(H_n=0\), proposed as a sufficient target in the previous note, is not needed for the arithmetic application and is not proved here for every \(n\).

## Spin-null lift

The following deduction supplies the geometric ingredient missing from mere surjectivity of the string orientation.

**Lemma.** For every positive \(e\equiv3\pmod4\), the orientation restricts to a surjection

\[
\ker\!\left(\Omega_e^{\mathrm{String}}
\longrightarrow\Omega_e^{\mathrm{Spin}}\right)
\longrightarrow\pi_e\mathrm{tmf}.
\tag{6}
\]

**Proof.** [Devalapurkar, arXiv:1911.10534v3](https://arxiv.org/html/1911.10534v3), Theorem 1.2, Construction 3.1 and Remark 3.3, supplies an integral spectrum \(B\), a factorization

\[
B\longrightarrow M\mathrm{String}\longrightarrow\mathrm{tmf},
\qquad
\pi_*B\twoheadrightarrow\pi_*\mathrm{tmf},
\tag{7}
\]

and

\[
H_*(B;\mathbb F_2)=\mathbb F_2[\zeta_1^8,\zeta_2^4],
\qquad |\zeta_1^8|=8,\quad|\zeta_2^4|=12.
\tag{8}
\]

Thus \(H^e(B;\mathbb F_2)=0\) for \(e\equiv3\pmod4\).

Use the Anderson–Brown–Peterson splitting of \(M\mathrm{Spin}_{(2)}\), in the precise connective-cover formulation stated in [Buchanan–McKean, arXiv:2312.08209v1, Definition 3.3 and Theorem 3.5](https://arxiv.org/html/2312.08209v1#S3). Its summands are connective covers \(\mathrm{ko}\langle8k\rangle\), \(\mathrm{ko}\langle8k+2\rangle\), and suspensions \(\Sigma^tH\mathbb F_2\).

For \(e\equiv3\pmod4\), every connective-cover summand has zero \(\pi_e\), since \(\pi_e\mathrm{ko}=0\). These are connective covers, not suspensions with shifted Bott degree. An Eilenberg–Mac Lane summand has nonzero \(\pi_e\) only if \(t=e\), and the composite \(B\to M\mathrm{Spin}\to\Sigma^eH\mathbb F_2\) is null because it represents an element of the zero group \(H^e(B;\mathbb F_2)\). Consequently

\[
\pi_eB\longrightarrow\pi_eM\mathrm{Spin}_{(2)}
\quad\text{is zero}.
\tag{9}
\]

Spin bordism has no odd torsion, and its rational groups vanish outside degrees divisible by four; these facts are also recalled in Buchanan–McKean, §2.3 and Lemma 8.3. Therefore localization at two detects all of \(\Omega_e^{\mathrm{Spin}}\), and the integral composite \(\pi_eB\to\Omega_e^{\mathrm{Spin}}\) is zero. Lift any element of \(\pi_e\mathrm{tmf}\) through (7); its image in string bordism is spin-nullbordant. ∎

This proof specifies a source of the lifts. It does not assume that every string representative of a given \(\mathrm{tmf}\) class bounds spin.

## Connective lift of the periodic boundary

**Lemma.** For every positive \(e\equiv3\pmod4\),

\[
\pi_e\mathrm{tmf}\longrightarrow\pi_e\mathrm{TMF}
\quad\text{is surjective}.
\tag{10}
\]

**Proof.** At each prime \(p\), the cusp-gluing square is Cartesian:

\[
\begin{matrix}
\mathrm{Tmf}^{\wedge}_p&\longrightarrow&KO[[q]]^{\wedge}_p\\
\downarrow&&\downarrow\\
\mathrm{TMF}^{\wedge}_p&\longrightarrow&KO((q))^{\wedge}_p.
\end{matrix}
\tag{11}
\]

The square is explicitly recorded in [Davies, *Constructing and calculating Adams operations on dualisable topological modular forms*, Documenta Mathematica 30 (2025), §2, p. 941](https://ems.press/content/serial-article-files/50897), from the Hill–Lawson cusp construction.

The Mayer–Vietoris sequence of (11) contains

\[
\pi_e\mathrm{Tmf}^{\wedge}_p\longrightarrow
\pi_e\mathrm{TMF}^{\wedge}_p\oplus\pi_eKO[[q]]^{\wedge}_p
\longrightarrow\pi_eKO((q))^{\wedge}_p.
\tag{12}
\]

Both \(KO\) groups in this display vanish for \(e\equiv3\pmod4\). Hence the first map surjects onto the periodic group. Since \(\mathrm{tmf}\) is the connective cover of \(\mathrm{Tmf}\), it has the same positive homotopy group as \(\mathrm{Tmf}\).

The odd \(\mathrm{TMF}\) groups in question are finite and supported at two and three, as in the coefficient description in [Tachikawa–Yamashita, arXiv:2305.06196v3, Appendix C](https://arxiv.org/html/2305.06196v3#A3). The connective groups are finitely generated. Surjectivity after completion at two and three therefore gives the integral surjectivity (10). ∎

Combining (6) and (10), every element of \(\pi_{48n-21}\mathrm{TMF}\) has a spin-nullbordant string representative. This is the degree of the boundary of \(y_n\), not the degree of \(y_n\) itself.

## Integral lattice and separating pairing

Set

\[
M_n=\mathrm{MF}^{!}_{-24n,\mathbb Z}
=\Delta^{-2n}\mathbb Z[j].
\tag{13}
\]

The image lattice of the \(\mathrm{TMF}\) character in this degree is

\[
L_n=\Phi(\pi_{-48n}\mathrm{TMF})
=\Delta^{-2n}\bigl(a\mathbb Z+j\mathbb Z[j]\bigr).
\tag{14}
\]

This is the specialization of [Tachikawa–Yamashita, v3, Fact C.3](https://arxiv.org/html/2305.06196v3#A3): a monomial of weight \(-24n\) has the form \(E_4^{3p}\Delta^{-2n-p}=\Delta^{-2n}j^p\); only \(p=0\) carries the factor \(a\). Thus \(M_n/L_n\cong\mathbb Z/a\).

There is a pairing

\[
\beta_n:M_n\times\mathcal Q_n\longrightarrow\mathbb Q/\mathbb Z,
\qquad
\beta_n(f,[r])=\frac12[q^0](\Delta f r).
\tag{15}
\]

The modular ambiguity has total weight two and zero constant coefficient. The even integral ambiguity contributes an integer. Therefore the pairing is well defined.

It separates the second argument. Here is an explicit argument, including the infinite-rank issue. For every integer \(k\), define the formal integral Laurent series

\[
u_k=E_4^{6n-4-3k}E_6\Delta^k=q^k+\text{higher powers}.
\tag{16}
\]

Negative powers of \(E_4\) are allowed in this formal expression because \(E_4\) is an integral power-series unit. For \(k\le m-1=2n-2\), the exponent of \(E_4\) is nonnegative, and these \(u_k\) form the usual triangular basis of weakly holomorphic modular forms of weight \(24n-10\). Subtracting finitely many rational multiples of them puts any \(r\) in a unique normal form

\[
r=\sum_{k\ge m}r_kq^k
\quad\text{modulo }\mathrm{MF}^{!}_{24n-10,\mathbb Q}.
\tag{17}
\]

For \(f_p=\Delta^{-2n}j^p\), \(p\ge0\), the series \(\Delta f_p\) starts with \(q^{-m-p}\), with leading coefficient one and all coefficients integral. If \(\beta_n(f_p,[r])=0\) for all \(p\), then \(p=0\) gives \(r_m\in2\mathbb Z\), \(p=1\) gives \(r_{m+1}\in2\mathbb Z\), and induction gives \(r_k\in2\mathbb Z\) for every \(k\ge m\). Thus \([r]=0\). The same triangular argument over \(\mathbb Q\), with all pairings equal to zero in \(\mathbb Q\), separates the rational quotient modulo modular forms alone.

No finite pole bound on \(P(j)\) was imposed in this argument: all \(p\ge0\) occur. Infinite sums are used only in the normal form (17), as formal power series.

## Saturation by Anderson duality

Let

\[
C=\operatorname{cofib}\bigl(\mathrm{TMF}\xrightarrow{\Phi}KO((q))\bigr).
\tag{18}
\]

The precise duality theorem needed here is [Tachikawa–Yamashita, v3, Theorem 2.32](https://arxiv.org/html/2305.06196v3#S2.SS2):

\[
C\simeq\Sigma^{-20}I_{\mathbb Z}\mathrm{TMF}.
\tag{19}
\]

This is a statement about periodic \(\mathrm{TMF}\) and its cusp cofiber. It is stronger than citing self-duality of compactified \(\mathrm{Tmf}\) alone. The rationalized pairing is the constant-term formula (15), with the factor \(1/2\) in the complex-index normalization; see that paper's equation (2.29) and Proposition 3.15.

**Saturation lemma.** If a bounded-denominator rational Laurent series \(r\) defines an integer-valued functional

\[
\lambda_r(x)=\frac12[q^0]\bigl(\Delta\Phi(x)r\bigr),
\qquad x\in\pi_{-48n}\mathrm{TMF},
\tag{20}
\]

then its class in \(\mathcal Q_n\) is the relative Witten genus of an actual \(y\in\pi_d(M\mathrm{Spin}/M\mathrm{String})\).

**Proof.** The Anderson universal-coefficient exact sequence, together with (19), surjects

\[
\pi_d C\longrightarrow
\operatorname{Hom}(\pi_{-48n}\mathrm{TMF},\mathbb Z).
\tag{21}
\]

Choose \(z\in\pi_dC\) mapping to \(\lambda_r\). This use of the universal-coefficient surjection does not require the source coefficient group to have finite rank. The rational formula for the pairing and the triangular separation following (17) imply

\[
z_{\mathbb Q}=[r]\in
\mathbb Q((q))/\mathrm{MF}^{!}_{24n-10,\mathbb Q}.
\tag{22}
\]

Indeed, the two sides pair equally with \(L_n\); since \(L_n\) spans \(M_n\) rationally, their difference pairs to zero with every \(f_p\), and hence vanishes in this rational quotient.

Take the boundary

\[
t=\partial z\in\pi_{d-1}\mathrm{TMF}
=\pi_{48n-21}\mathrm{TMF}.
\tag{23}
\]

The preceding two lifting lemmas give a string bordism class \(b\in\Omega_{d-1}^{\mathrm{String}}\) whose \(\mathrm{TMF}\) image is \(t\) and which bounds a spin manifold. Choose such a spin filling. The resulting relative class \(y\) has boundary \(b\).

The compatible spin and string orientations induce a map \(M\mathrm{Spin}/M\mathrm{String}\to C\), and the rational image is the relative Witten genus. This compatibility is the relative-orientation construction in Tachikawa–Yamashita, §2.3. The classes \(z\) and the image of \(y\) have the same boundary \(t\), so their difference lies in the image of

\[
\pi_dKO((q))=2\mathbb Z((q)),
\tag{24}
\]

by the cofiber exact sequence. Equations (22)–(24) prove that \(y\) has class \([r]\) in \(\mathcal Q_n\). ∎

## Proof of the image theorem

Every relative class \(y\) maps to an integral class in \(C\), so its image in \(\mathcal Q_n\) pairs trivially modulo \(\mathbb Z\) with \(L_n\). By the separating pairing (15), the image embeds in

\[
\operatorname{Hom}(M_n/L_n,\mathbb Q/\mathbb Z)
\cong\mathbb Z/a.
\tag{25}
\]

Now set \(r_g=(g/12)E_2\Delta^m\). It pairs with \(f_0=\Delta^{-2n}\) to \(g/24=1/a\). For \(p\ge1\),

\[
\beta_n(f_p,[r_g])
=\frac g{24}[q^0](E_2j^p)=0\pmod{\mathbb Z}.
\tag{26}
\]

The last equality follows from \(E_2\equiv1\pmod{24}\) and \([q^0]j^p\in24\mathbb Z\), proved in the previous note. Hence the rational functional associated to \(r_g\) is integer-valued on \(L_n\), and therefore on \(\pi_{-48n}\mathrm{TMF}\). The saturation lemma realizes \([r_g]\) geometrically. Its pairing with \(f_0\) has order \(a\), so it exhausts the group in (25).

Finally,

\[
\frac n6E_2\Delta^m=\frac{2n}{g}r_g,
\qquad
\gcd\!\left(\frac{2n}{g},\frac{24}{g}\right)=1.
\tag{27}
\]

Thus this second representative is also a generator, proving (4) and the existence assertion (5). ∎

The argument uses the character lattice and the exact duality theorem directly. It does not use the denominator printed in Tachikawa–Yamashita Proposition 3.43, which is inconsistent with that paper's Fact C.3. This avoids transferring a normalization error into the geometric construction.

## Consequence for the VOA problem

Let \(Z_V=P(j)\) and \(W_V=\Delta^{-2n}Z_V\), as in the previous note. For the geometric class \(y_n\) now constructed, define its relative numerical expression by

\[
\mathcal I_n(V)=
\frac12[q^0]\bigl(\Delta W_V
\operatorname{Wit}_{\mathrm{rel}}(y_n)\bigr).
\tag{28}
\]

The modular ambiguity in (5) contributes zero. The \(2H_n\) ambiguity contributes an integer because \(\Delta W_V\in\mathbb Z((q))\). Consequently

\[
\mathcal I_n(V)\equiv
\frac n{12}[q^0](E_2Z_V)
\equiv\frac{n\dim V_n}{12}
\pmod{\mathbb Z}.
\tag{29}
\]

Thus an integral net-theoretic index with the trace formula (28), for this one class in each degree, would prove the unitary Lin–Pei assertion. It would not require an assignment of a full \(\mathrm{TMF}\) class to every net.

The remaining issue is now specifically the field-theory pairing, rather than the existence of a geometric bordism test. The supplied VOA–net theorem gives the actual vacuum character, local operator algebra and finite-sector data. It does not identify the numerical relative expression (28) with a Fredholm index or produce the required cancellation of its boundary eta term. An ordinary APS index formed from the graded \(KO((q))\) coefficient data is integral, but it differs from the relative Witten expression by boundary data; dropping that correction would assume the desired conclusion.

The relevant analytic statements were read directly in the supplied version: [Theorem 1.1](../input/openai/unitary-voa-conformal-nets/main.tex), the annulus-range and Hilbert-state-insertion lemmas in [§3](../input/openai/unitary-voa-conformal-nets/03-annuli.tex), and the transport of duality maps in [§8](../input/openai/unitary-voa-conformal-nets/08-exhaustion.tex). The inserted point labels there are vectors of \(V\); the estimates construct bounded local operators and their norm limits. They do not construct an extension of a two-dimensional field theory down to points or a coupling over the \((48n-21)\)-dimensional string boundary above. In particular, their exact annulus-preimage identities do not supply an APS boundary trivialization for \(b_n\).

Equivalently, the torsion component of the string-background anomaly associated to the \(KO((q))\) character must vanish on the particular spin-nullbordant string boundary \(b_n=\partial y_n\). Formula (29) computes that obstruction. The construction of \(b_n\) is independent of \(V\). A local-net argument trivializing this one boundary anomaly is a concrete sufficient target; no such trivialization follows merely from complete rationality or the existing evaluation/coevaluation identities.

The subsequent [finite eta construction](net-relative-pairing.md) realizes this obstruction by an ordinary Dirac operator with a finite virtual real twist and a string counterterm. It is available for the full complex VOA class, without a real form or a net construction. Its existence is therefore no longer an analytic gap; its triviality on \(b_n\) remains unproved. An actual locally normal Virasoro-net representation in that note has bounded annulus operations and nonzero obstruction, isolating the additional use of local state-field products needed for cancellation.

The separate [Toda-generator construction](relative-toda-generator.md) gives literal relative-genus representatives in degrees 28 and 76, without the \(2H_n\) ambiguity. Those explicit representatives strengthen the beginning of the general image theorem but are not needed for its all-degree conclusion.
