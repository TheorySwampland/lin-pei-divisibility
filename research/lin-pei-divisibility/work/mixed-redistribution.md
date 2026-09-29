# Mixed redistribution at pole two

Status: an actual bracket-weight-nine vacuum commutator supplies the direction missing from all-weight-seven corrections. Together with the existing two primary states, it realizes every zero-sum scalar redistribution at pole bound two for Moonshine. The result is specific to this actual VOA and does not establish universal redistribution. The state witness and this application passed independent review. Pole two is the earlier all-weight-seven minimum; it is not a minimum after arbitrary mixed weights are allowed.

This note uses the actual Moonshine VOA, \(V=V^\natural\), \(c=24\), \(Z_V=J=j-744\). The [all-weight-seven correction calculation](anomaly-redistribution.md) proves that its pole-two correction profile is zero. The [existing normalized matrix](moonshine-matrix.md) has scalar contributions \((4,-8)\) on grades two and three. All other contributing grades have zero skew trace.

## An actual vacuum commutator

Set

\[
u=L[-2]^2\mathbf1\in V_{[4]},
\qquad v=L[-3]^2\mathbf1\in V_{[6]},
\qquad a_9=u[0]v\in V_{[9]}.
\tag{1}
\]

The zero-mode commutator identity gives

\[
Q_9=o(a_9)=[o(u),o(v)].
\tag{2}
\]

The bracket expressions have rational real Virasoro coefficients. The Moonshine unitary involution fixes its conformal vector, hence fixes \(u,v,a_9\). Even bracket parity makes \(o(u),o(v)\) Hermitian, so (2) is skew-Hermitian. Equivalently, use the bracket-parity transpose identity and the same unitary real structure.

These vacuum Virasoro zero modes preserve each Virasoro highest-weight module. On a one-dimensional grade of such a module, the commutator in (2) is zero. Since \(V_1=0\), each summand contributing to \(V_2\) or \(V_3\) is either a one-dimensional vacuum grade, a highest-weight line, or a first descendant of such a line. Therefore

\[
Q_9|_{V_2}=Q_9|_{V_3}=0.
\tag{3}
\]

It does not vanish on \(V_4\). In the vacuum basis \((L(-4)\mathbf1,L(-2)^2\mathbf1)\), its restriction is

\[
Q_9=12(2c-1)
\begin{pmatrix}
36&6(c+8)\\
-60&-36
\end{pmatrix},\qquad c=24.
\tag{4}
\]

The inner matrix has squared trace \(-144(5c+22)\). Thus it is nonzero; the skew-Hermitian property gives

\[
\operatorname{Tr}_{V_4}Q_9^2<0.
\tag{5}
\]

The construction, commutator identity, low-grade vanishing, and explicit matrix (4) are proved and independently reviewed in the [Virasoro arithmetic note](virasoro-arithmetic.md). Only this actual witness is used below. No integral form or arithmetic characteristic polynomial of \(Q_9\) is needed for redistribution; the later square-span enlargement remains available for the finite matrix decomposition.

## Its anomaly is determined by the missing grades

Write

\[
T_9=\operatorname{Tr}_VQ_9^2q^{L_0-1},
\qquad A_9=Z(a_9[1]a_9),
\qquad \alpha=[q^{-1}]A_9.
\]

By (3), \(T_9=O(q^3)\). Zhu recursion gives

\[
T_9-\frac1{12}E_2A_9\in M_{18}^!,
\qquad A_9\in M_{16}^!,
\qquad [q^0]A_9=0.
\tag{6}
\]

A weight-sixteen modular form with pole at most one has the form \(E_4\Delta\) times a polynomial in \(j\) of degree at most two. Its zero constant coefficient therefore gives

\[
A_9=E_4\Delta\bigl(\alpha(j^2-1704j)+\gamma\bigr).
\tag{7}
\]

For example, this description follows directly from the three monomials of weight 28 after multiplying by \(\Delta\); no assertion about arbitrary anomaly sections is used. Set

\[
C_9=\frac{E_4^2}{\Delta^2}\in M_{-16}^!.
\]

It has pole two. Since \(C_9T_9=O(q)\), the weight-two residue identity applied to (6) gives

\[
0=\operatorname{CT}(E_2 C_9 A_9).
\]

Using \(E_4^3=j\Delta\) and

\[
\operatorname{CT}(E_2j)=720,\qquad
\operatorname{CT}(E_2j^2)=911520,\qquad
\operatorname{CT}(E_2j^3)=1301011200,
\]

one obtains \(\gamma=350304\alpha\). Hence

\[
\boxed{A_9=\alpha E_4\Delta(j^2-1704j+350304),}
\tag{8}
\]

and

\[
\boxed{C_9A_9=\alpha G(j),
\qquad G(j)=j^3-1704j^2+350304j.}
\tag{9}
\]

Moreover, \(\alpha\ne0\). Otherwise (7) and the residue equation force \(A_9=0\). Then (6) would put \(T_9\) in \(S_{18}=\mathbb C\Delta E_6\), whose nonzero elements start at \(q\), contrary to \(T_9=O(q^3)\) and (5).

## Cancellation with the primary pair

Use the actual states \(a_0,a_1\) from the [Moonshine contraction span](contraction-span.md). Their contraction traces are

\[
A_i=\Delta(\alpha_iH+12t_i),
\quad H=j^2-1464j+142560,
\quad \alpha_0\ne0,\ t_0=0,\ t_1\ne0.
\]

The exact polynomial division is

\[
G=H(j-240)+34214400-143616j.
\tag{10}
\]

Choose the aggregate primary multipliers

\[
P_\alpha=-\alpha(j-240),
\qquad P_t=\alpha(11968j-2851200).
\tag{11}
\]

They are realized by

\[
P_1=P_t/t_1,
\qquad P_0=(P_\alpha-\alpha_1P_1)/\alpha_0,
\qquad C_i=P_i/\Delta.
\tag{12}
\]

All these multipliers have pole at most two. The diagonal matrix with entries \(C_0,C_1,C_9\) is anomaly-free, because

\[
C_0A_0+C_1A_1+C_9A_9
=P_\alpha H+12P_t+\alpha G=0.
\tag{13}
\]

Let \(\eta_s\) be its separate grade contribution to the constant term. Equation (3) removes the new state's contribution at grades two and three. The primary trace formula from the all-weight-seven calculation is \(T_i=\alpha_iS+t_iW\), where

\[
S=\frac\Delta{12}(E_2H+J D_qj)=5765760q^2+O(q^3),
\qquad W=E_2\Delta=q-48q^2+O(q^3).
\]

Since \([q^{-1}](j/\Delta)=768\) and \([q^{-1}]\Delta^{-1}=1\), equations (11)–(12) give

\[
\eta_2=\alpha(11968\cdot768-2851200)=6340224\alpha.
\]

The total is zero by (13), so

\[
\boxed{(\eta_2,\eta_3)=6340224\alpha(1,-1)\ne(0,0).}
\tag{14}
\]

The same value of \(\eta_3\) follows directly from the displayed coefficients of \(S\) and \(W\).

**Theorem.** For actual Moonshine, bracket weights seven and nine at pole bound two realize the entire zero-sum scalar redistribution space on the contributing grades. In particular, every profile

\[
(z,-4-z),\qquad z\in\mathbb C,
\tag{15}
\]

is attained by a complex anomaly normalization of \(2J\) in this enlarged state family.

**Proof.** Add an arbitrary complex multiple of the correction matrix (12)–(13) to the existing pole-two normalization. Its profile is \((4,-8)+\lambda6340224\alpha(1,-1)\). Since \(\alpha\ne0\), this is precisely (15). ∎

For instance, one can now attain \((0,-4)\), which the pole-two all-weight-seven family could not reach. When \(z\in2\mathbb Z\), every profile entry is even. The higher Zhu zero-row enlargement and the arithmetic square-span theorem then supply the combined-operator decompositions in the mixed criterion.

## Full modular trace of the correction

The full anomaly-free trace of (13) lies in \(M_2^!\) and has pole at most one. Its \(q^{-1}\) coefficient is \(11968\alpha\), while \(D_qj=-q^{-1}+O(q)\). Since the pole-one weight-two space is \(\mathbb C D_qj\),

\[
\boxed{C_0T_0+C_1T_1+C_9T_9=-11968\alpha D_qj.}
\tag{16}
\]

Multiplying this correction by polynomials in \(j\) realizes all of \(M_2^!=D_qj\,\mathbb C[j]\) as full anomaly-free traces. This does not by itself prove arbitrary separate-grade redistribution at larger pole bounds: full trace and grade profile are distinct linear maps. Equation (14), rather than merely the span of (16), establishes the stated pole-two redistribution theorem.

## Scope and verification

The construction uses the known Moonshine character, the actual primary pair, and an actual vacuum commutator. It supplies a noncircular example of full redistribution and shows that the earlier fixed-weight deficit disappears after a specific mixed-weight enlargement. It does not assert that the analogous vacuum state supplies arbitrary anomaly sections for a general VOA.

Run the exact check with

```sh
uv run research/lin-pei-divisibility/work/mixed_redistribution_check.py
```

The script verifies the modular constants, polynomial cancellation, grade profile, and the stated nonzero vacuum matrix. The zero-mode identification of that matrix is a separate VOA calculation, not inferred from its numerical entries alone.

## Review

A focused independent review passed the weight-sixteen form description, residue constants, nonvanishing of \(\alpha\), polynomial cancellation, separate-grade profile, and full modular trace. It ran the exact script and checked the limitation on interpreting full trace span. The review also found a stronger normalization using the earlier bracket-weight-five witness at pole one. Accordingly, this note makes no optimality claim for the mixed pole-two construction; its result is full redistribution at the stated pole bound.
