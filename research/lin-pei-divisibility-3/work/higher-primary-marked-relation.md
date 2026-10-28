# Higher operations on the marked primary trace

Research date: 2026-10-28. The operation \(b_4(s)=2\pi_4(s_{-1}s)\) has been continued by actual state formulas. There is an integral restricted square through weight eight, a genuine integral weight-six primary obtained from the self-OPE of \(b_4(s)\), and integral modular descendant operations in weights six and eight. Their relations retain the lower products and all coordinate contacts. None removes the surviving odd-\(n\) constant: the new primary operation transfers a specified weight-four constant to weight six, while the modular descendant operations carry an \(E_4\) contribution to dyadic unit multiples of \(E_6\) and \(E_4^2\).

The current-free hypothesis can be weakened precisely. The diagonal \(b_4\) operation and the new self-square calculations work on the unshrunk quasiprimary lattice \(S_2\cap\ker L_1\) even when currents occur. Passing an arbitrary weight-two state into that lattice introduces a factor two, recorded below; no saturation is asserted for free.

The marked half-class remains unresolved. These are author derivations, not a new review of the preceding \(b_4\) theorem, a family divisibility test, or a construction of a counterexample.

## Source and current correction

Choose the arithmetic representative and full coordinate-compatible integral seed supplied by [the global seed theorem](conformal-dvr-seed.md#global-model-over-a-number-field) and [the formal-coordinate theorem](integral-coordinate-action.md). Work over a DVR \(R\) above two, with fraction field \(K\), central charge \(c=24n\), normalized form \(B\), and \(D=\dim V_n\). The original complex VOA and this representative have the same character and selected rational scalars; their OPEs need not be isomorphic.

Let

\[
Q=S_2\cap\ker L_1,\qquad T=L_{-1},
\qquad F_a=\operatorname{Tr}_V o(a)q^{L_0-n},
\qquad \theta=q\frac{d}{dq}.
\tag{1}
\]

The diagonal calculation in [marked-quadratic-relation.md](marked-quadratic-relation.md#an-integral-divided-primary-operation) only needs \(s\in Q\). Indeed, skew symmetry gives

\[
s_2s=0,\qquad s_0s=\frac12T(s_1s),
\tag{2}
\]

and quasiprimary covariance gives \(L_1(s_1s)=0\) and \(L_2(s_1s)=2B(s,s)\mathbf1\). Writing \(s\) as its conformal part plus a weight-two primary then gives exactly the same diagonal descendant system as in the current-free proof. Consequently the already explicit operation extends to

\[
b=b_4(s)\in S_4\cap\mathcal P_4,\qquad
F_b\equiv-(\theta+n)F_{s_1s}\pmod{2R((q))}
\quad(s\in Q).
\tag{3}
\]

No new formula is imposed on mixed products of different weight-two states, where current terms can occur. If \(V_1=0\), then \(Q=S_2\).

There is an integral current correction for arbitrary \(s\in S_2\):

\[
J(s)=2s-TL_1s,\qquad
J(S_2)\subseteq Q,\qquad
J|_Q=2I,\qquad J^2=2J.
\tag{4}
\]

Here \(L_1V_1=0\), so \(L_1T(L_1s)=2L_1s\). Adjointness also gives

\[
\boxed{
B(Js,Js)=4B(s,s)-2B(L_1s,L_1s).
}
\tag{5}
\]

Thus (4) is twice the rational quasiprimary projector. It does not identify the unshrunk \(Q\) with the evenized source, and it may lose the primitive dyadic value. This is the exact remaining source issue when one wants an operation on every element of \(S_2\), rather than on its saturated kernel \(Q\).

## The odd diagonal product has no new primary component

The nearest odd-weight candidate can be evaluated without a modular inference. For \(s\in Q\), put \(g=s_1s\). Skew symmetry at mode \(-2\), using (2), gives

\[
2s_{-2}s
=T(s_{-1}s)-\frac1{12}T^3g.
\]

Since \(Tg=2s_0s\), this is the integral dyadic identity

\[
\boxed{
T(s_{-1}s)
=2s_{-2}s+\frac13T^{[2]}(s_0s).
}
\tag{6}
\]

All terms lie in the original seed. Both terms on the right that express \(s_{-2}s\) rationally are translation descendants, so its weight-five primary component is zero. Its trace is exactly

\[
F_{s_{-2}s}=-2F_{s_{-1}s}+F_g.
\tag{7}
\]

For an integral primary \(s\), the square-bracket odd state has the explicit ordinary-coordinate expression

\[
s[-2]s=s_{-2}s+2s_{-1}s+\frac{13}{12}s_0s+\frac1{12}g.
\tag{8}
\]

The vacuum product contributes no term in this coefficient. Since \(F_{s_0s}=-F_g\), equation (7) already makes the trace of (8) zero. Holomorphic odd-weight modularity therefore adds no new equation on the \(b_4\) constant in this diagonal attempt. In particular, clearing the coordinate denominators in (8) and calling its trace zero does not isolate a divided \(b_4\) trace.

## A complete restricted square through weight eight

Let \(b\in S_4\) be homogeneous; primarity is unnecessary for this operator identity. Define the integral, generally inhomogeneous state

\[
\boxed{
\mathsf P(b)
=b_{-1}b-6b_1b+13b_3b-8b_5b.
}
\tag{9}
\]

Its highest weight is eight. On every homogeneous space,

\[
\boxed{
o(\mathsf P(b))
=o(b)^2+2\sum_{k\ge1}b_{3-k}b_{3+k}.
}
\tag{10}
\]

The sum is finite on \(V_m\), since its rightmost mode lowers the weight by \(k\). Every return is an actual integral mode composition.

Here is a derivation retaining the commutator and descendant contributions. Normal ordering, paired about the zero mode \(b_3\), gives

\[
o(b_{-1}b)
=b_3^2+2\sum_{k\ge1}b_{3-k}b_{3+k}
+o(C_4(b)),
\tag{11}
\]

where the finite commutator sum is

\[
C_4(b)
=3b_0b+15b_1b+31b_2b+34b_3b
+21b_4b+7b_5b+b_6b.
\tag{12}
\]

The coefficients are
\(\sum_{k=1}^{3}\binom{3+k}{j}
=\binom7{j+1}-\binom4{j+1}\).
Skew symmetry and the exact zero-mode formula for divided translations give

\[
\begin{aligned}
b_6b&=0,\\
o(b_4b)&=-o(b_5b),\\
o(b_2b)&=-2o(b_3b)+o(b_5b),\\
o(b_0b)&=-3o(b_1b)+5o(b_3b)-3o(b_5b).
\end{aligned}
\tag{13}
\]

For the first identity, \(2b_6b=T(b_7b)=0\). Substitution yields
\(o(C_4(b))=6o(b_1b)-13o(b_3b)+8o(b_5b)\), proving (10).

If \(a_m=\operatorname{Tr}_{V_m}o(b)\), Newton's integral quadratic identity now implies

\[
\boxed{
\operatorname{Tr}_{V_m}o(\mathsf P(b))
\equiv a_m^2\pmod{2R}.
}
\tag{14}
\]

This is coefficientwise Frobenius, not substitution \(q\mapsto q^2\). Over \(\mathbb Z_2\), the right side is congruent to \(a_m\). Over a general dyadic residue ring the square must remain. Thus this genuine higher operation does not automatically kill a unit critical coefficient; it carries that coefficient to its square.

Equations (9)–(14) are a restricted-square relation for actual zero-mode operators. They do not claim that \(\mathsf P(b)\) is central or a weight-eight primary. The lower products \(b_1b,b_3b,b_5b\) are exactly the additional OPE data which a primary projection must retain.

## The next genuine primary operation

Now take \(b=b_4(s)\), \(s\in Q\), and assume \(n\) is odd. The companion [square calculation](higher-primary-square.md) proves, from the actual modulo-two source of \(b_4\),

\[
x=B(b,b)\in4R,\qquad g_2=b_5b\in2S_2.
\tag{15}
\]

It retains the actual primary parts

\[
u_2=\pi_2(g_2),\qquad
v_4=\pi_4(b_3b),\qquad
w_6=\pi_6(b_1b).
\tag{16}
\]

Here \(v_4\) is a new state from the self-OPE of \(b\); it is not identified with the original \(b\). The full descendant calculation proves \(u_2\in2S_2\) and \(v_4\in S_4\cap\mathcal P_4\). The weight-six product has the following actual \(v_4\)-descendant block:

\[
\frac{7}{18(n+1)}L_{-2}v_4
+\frac{15n+8}{108(n+1)}T^2v_4.
\tag{17}
\]

The companion note displays the other primary and vacuum blocks as well. In particular the factor \(n+1\) in (17) is not removed by assuming an integral splitting into Virasoro summands.

After the complete source is normalized, there is nevertheless a genuine integral primary:

\[
\boxed{
B_6(s)=2(n+1)\pi_6\!\left(b_4(s)_1b_4(s)\right)
\in S_6\cap\mathcal P_6.
}
\tag{18}
\]

Its modulo-two state and full trace are

\[
\boxed{
B_6(s)\equiv-L_{-2}v_4-T^{[2]}v_4\pmod{2S_6},
\qquad
F_{B_6(s)}\equiv-(\theta+n)F_{v_4}\pmod{2R((q))}.
}
\tag{19}
\]

The other descendant blocks vanish modulo two only after (15) and the complete normalization are used. The diagonal trace remains

\[
\operatorname{Tr}_{V_n}o(B_6(s))
\equiv \operatorname{Tr}_{V_n}o(v_4)\pmod{2R}
\qquad(n\text{ odd}).
\tag{20}
\]

For holomorphic \(V\), write \(F_{v_4}=E_4P(j)\) and \(F_{B_6(s)}=E_6Q(j)\). Integral coefficients follow from the actual integral states and the triangular Fourier expansions. Since \(E_4,E_6\equiv1\) and \(\theta j\equiv j\pmod2\),

\[
\boxed{Q(j)\equiv jP'(j)+nP(j)\pmod{2R[j]}.}
\tag{21}
\]

For odd \(n\), the new \(E_6\) constant agrees with the surviving \(E_4\) constant of \(v_4\). This is a compatible relation from actual primary states, but it transfers rather than annihilates that coefficient. The exact pole bound is at most \(n-2\) when \(V_1=0\); allowing currents can increase that bound and does not alter the displayed constant comparison.

Together, (10) and (19) locate the next unresolved data in \(b_{-1}b\) and the primary \(v_4\), rather than in an arbitrarily selected modular form.

## Integral modular continuation of the original weight-four state

There is also a fully explicit descendant calculation showing how the original surviving \(E_4\) coefficient passes through weights six and eight. It is useful because an omitted coordinate contact would incorrectly suggest an extra parity condition.

For any integral primary \(b\) of weight four, put

\[
Q_6=L_{-2}b-\frac13T^{[2]}b,\qquad
Q_8=L_{-2}Q_6-\frac3{13}T^{[2]}Q_6.
\tag{22}
\]

Both are integral quasiprimary states. In particular,

\[
L_2Q_6=12(n+1)b,\qquad L_mQ_6=0\quad(m\ge3).
\tag{23}
\]

They are characteristic-zero descendants, not new primary states. With normalized Eisenstein series, their exact traces are

\[
F_{Q_6}
=\left(\theta+n+1-\frac{E_2}{3}\right)F_b,
\tag{24}
\]

\[
F_{Q_8}
=\left(\theta+n+\frac{43}{26}-\frac{E_2}{2}\right)F_{Q_6}
+\frac{n+1}{60}(E_4+10E_2-11)F_b.
\tag{25}
\]

These follow from the ordinary-mode recursion; the last term is forced by (23). For \(b=b_4(s)\), its already proved physical-grade parity gives
\(F_{Q_6}\equiv F_b\) and \(F_{Q_8}\equiv0\pmod2\).
The apparently half-integral coefficient in (25) is actually

\[
\frac{43}{26}-\frac{E_2}{2}
=\frac{15}{13}+12\sum_{r\ge1}\sigma_1(r)q^r,
\]

so this evenness does not permit dropping its constant contact.

Define the Serre derivative
\(\mathcal D_k=\theta-\frac{k}{12}E_2\),
and set \(a=n+1\). There are integral, generally inhomogeneous states

\[
M_6(b)=Q_6-ab,
\tag{26}
\]

\[
\boxed{
\begin{aligned}
M_8(b)={}&2Q_8-\left(4n+\frac{69}{13}\right)Q_6
-2aL_{-4}b-5aL_{-3}b\\
&-4aL_{-2}b-aTb
+\left(2a^2+\frac a3\right)b,
\end{aligned}}
\tag{27}
\]

with the exact modular traces

\[
\boxed{
F_{M_6(b)}=\mathcal D_4F_b,\qquad
F_{M_8(b)}=2\mathcal D_6\mathcal D_4F_b.
}
\tag{28}
\]

Every displayed coefficient is dyadically integral. To check the second comparison without deleting its lower-weight terms, the square-bracket coefficient on a primary \(b\) is

\[
L[-4]b
=L_{-4}b+\frac52L_{-3}b+2L_{-2}b+\frac12Tb+\frac1{60}b,
\qquad
F_{L[-4]b}=\frac1{60}E_4F_b.
\tag{29}
\]

The bracket formula follows by expanding the actual coordinate change \(e^z-1\); the trace identity is Zhu recursion. The square-bracket convention and recursion are those in [Mason–Tuite, *Vertex operators and modular forms*, Sections 5, 9, and 14](https://library.slmath.org/books/Book57/files/40mason.pdf). Substituting (24)–(25) and (29) gives (27)–(28): the \(1/30\) terms combine to \(a/3\), so no nonintegral coordinate state is being declared integral separately.

If the actual \(F_b\) has a surviving holomorphic component \(\lambda E_4\), these same state operations carry that component to

\[
\lambda E_4
\ \xmapsto{\,M_6\,}\
-\frac{\lambda}{3}E_6,
\qquad
\lambda E_4
\ \xmapsto{\,M_8\,}\
\frac{\lambda}{3}E_4^2.
\tag{30}
\]

The multipliers are dyadic units. This conclusion is obtained from genuine integral descendants of the fixed state \(b\), not by postulating unrelated modular forms with arbitrary constants. It explains explicitly why the next Serre-derivative operation does not eliminate the marked parity.

## What remains after the higher relation

The new operation (18) is an actual integral weight-six primary, and (9) is an integral restricted square carrying the full weight-eight normal-order source. Their identities place concrete compatibility conditions on the actual OPE traces. The odd diagonal product (6) supplies no new primary, while the integral modular continuation (26)–(30) preserves a possible nonzero odd-\(n\) constant.

None of these statements proves that the marked value
\(nq(t_n)=n^2D^2/24\bmod R\) vanishes. The surviving data are now specific: the original integral weight-four primary coefficient, the new primary \(v_4=\pi_4(b_4(s)_3b_4(s))\), and the weight-eight square source with its lower products retained. The next missing step is a holomorphic relation controlling those compatible primary coefficients, or an actual comparison that evaluates them on the original marked dual class.

The unshrunk source must remain visible. Evenizing the seed or using the factor-two current correction (4) can erase the primal norm test without changing the marked dual obstruction. The higher identities above do not replace that source comparison by saturation, generic rationality, or a choice of modular forms.
