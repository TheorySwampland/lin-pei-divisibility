# A primary trace relation for the dyadic quadratic defect

Research date: 2026-10-28. For \(V_1=0\), an explicit integral quadratic operation \(b_4:S_2\to S_4\cap\mathcal P_4\) is constructed from the actual Griess product and Virasoro descendants. It is twice the weight-four primary component of \(s_{-1}s\). Its integrality holds at two for every \(n\geq1\), without a perfect pairing. Its full graded trace satisfies

\[
\boxed{
F_{b_4(s)}
\equiv-(\theta+n)F_{s_1s}\pmod{2R((q))},
\qquad
\operatorname{Tr}_{V_n}o(b_4(s))
\equiv-\frac{nD}{6}B(s,s)\pmod{2R}.
}
\tag{1}
\]

Here \(D=\dim V_n\), \(\theta=q\,d/dq\), and \(F_v=\operatorname{Tr}_V o(v)q^{L_0-n}\). Thus the integral primary trace is even in every even physical grade. On the unresolved branch \(n\) odd and \(D\equiv2\pmod4\), its critical trace is congruent to \(B(s,s)\) modulo \(2R\). The associated weight-four modular form has a precise parity restriction, but a nonzero constant coefficient is still allowed when \(n\) is odd. This is a concrete holomorphic OPE relation, not a vanishing theorem for the marked discriminant value.

The derivations below retain the complete critical trace source and all weight-four descendant terms. They are author derivations awaiting independent review. No Tate power operation, family scan, or new integral self-duality hypothesis is used.

## Source and local setting

Use the [arithmetic specialization](arithmetic-finite-presentation.md#statement) and [global conformal seed](conformal-dvr-seed.md#global-model-over-a-number-field) to choose an eligible number-field representative with the same entire character as the original complex VOA. Denote that representative by \(V\). Its OPE need not be isomorphic to the original OPE; the character-level target and selected rational scalars agree. Localize its seed at a prime above two, obtaining a characteristic-zero DVR \(R\), fraction field \(K\), and a full graded seed \(S\) with vacuum, \(\omega\), all modes, divided \(L_{\pm1}\), and integral normalized form \(B\).

Keep this original seed \(S\), and denote its [even replacement](discriminant-quadratic.md#an-even-grade-two-seed-can-be-arranged) by

\[
S^{\mathrm e}=(S\cap\operatorname{Vir}(\omega))+2S,
\qquad M=S^{\mathrm e}_2=R\omega+2S_2.
\]

In fact \(B(M,M)\subseteq2R\) and \(B(a,a)\in4R\) for \(a\in M\), since \(B(\omega,\omega)=12n\). This stronger source restriction matters below. The new operation \(b_4\) is defined on the original \(S_2\), not just \(M\). No grade is assumed perfect. Assume \(V_1=0\), so

\[
V_2=K\omega\perp\mathcal P_2,
\qquad
\mathcal P_2=\{a\in V_2:L_m a=0\ (m>0)\}.
\tag{2}
\]

Let \(P=S_n\), \(D=\operatorname{rank}_R P\), and \(c=24n\). For \(a\in S_2\), put \(\rho_n(a)=a_1|_P\). This is an integral endomorphism; no claim that \(\rho_n\) is a representation of the nonassociative Griess product is needed.

The actual complete trace state is

\[
\tau_n=(-1)^n\sum_{i,j,k\geq0}(-1)^j
\bigl(L_1^{[k]}u_i\bigr)_{2n-j-k-3}L_1^{[j]}u^i,
\qquad
B(\tau_n,a)=\operatorname{Tr}_{V_n}o(a),
\qquad
\tau_n=\frac D{12}\omega.
\tag{3}
\]

This is the [complete descendant source](../../lin-pei-divisibility/work/full-grade-trace-casimir.md), using the original grade-\(n\) pairing. For every \(a\in\mathcal P_2\),

\[
\operatorname{Tr}_{V_n}\rho_n(a)=0.
\tag{4}
\]

It is (3), or equivalently the holomorphic weight-two residue identity, that supplies (4). The primary trace is not discarded by replacing the complete Casimir with its leading term.

## An integral quadratic identity from actual modes

Fix \(a\in S_2\cap\mathcal P_2\), and put

\[
x=B(a,a),\qquad g=a_1a.
\tag{5}
\]

Skew symmetry gives \(a_2a=0\) and \(a_0a=\tfrac12L_{-1}g\). Normal ordering yields the exact operator identity on each finite grade:

\[
\boxed{
o(a_{-1}a)
=a_1^2+o(g)
+2\sum_{m\geq1}a_{1-m}a_{1+m}.
}
\tag{6}
\]

The sum is finite on \(V_n\), since its rightmost mode lowers conformal weight by \(m\). For example, before combining terms, the normal-order formula is

\[
o(a_{-1}a)
=a_1^2+a_2a_0+a_0a_2
+2\sum_{m\geq2}a_{1-m}a_{1+m},
\]

and the actual commutator \([a_2,a_0]=g_1\) proves (6).

For every integral endomorphism \(A\) of the free module \(P\), the second characteristic-polynomial coefficient satisfies

\[
e_2(A)=\frac{(\operatorname{Tr}A)^2-\operatorname{Tr}(A^2)}2\in R.
\tag{7}
\]

Apply this to \(A=\rho_n(a)\) and use (4). Then

\[
\operatorname{Tr}_{V_n}\rho_n(a)^2=-2e_2(\rho_n(a))\in2R.
\tag{8}
\]

This works over ramified dyadic DVRs as well as over \(\mathbb Z_2\); no Frobenius-linearity convention on the residue field is involved. Every return in (6) is an integral product of original modes. Hence

\[
\frac{\operatorname{Tr}_{V_n}o(a_{-1}a)
-\operatorname{Tr}_{V_n}o(g)}2
=-e_2(\rho_n(a))
+\sum_{m\geq1}\operatorname{Tr}_{V_n}
(a_{1-m}a_{1+m})
\in R.
\tag{9}
\]

The pairing identity \(B(\omega,g)=2x\), followed by (3), gives the promised OPE parity:

\[
\boxed{
\operatorname{Tr}_{V_n}o(a_{-1}a)
-\frac D6 B(a,a)\in2R.
}
\tag{10}
\]

Equation (10) uses holomorphicity through the actual critical trace (4). It is stronger information about this particular OPE square than an abstract bilinear-isotropy assertion. It does not yet evaluate \(q([\tau_n])\).

## The ordinary-mode two-point function

Write

\[
F_v(q)=\operatorname{Tr}_V o(v)q^{L_0-n},
\qquad
Z(q)=F_{\mathbf1}(q),
\qquad
H_a(q)=\operatorname{Tr}_V a_1^2q^{L_0-n},
\qquad \theta=q\frac{d}{dq}.
\tag{11}
\]

Use the standard normalized Eisenstein series

\[
E_2=1-24\sum_{r\geq1}\sigma_1(r)q^r,
\qquad
E_4=1+240\sum_{r\geq1}\sigma_3(r)q^r.
\tag{12}
\]

The actual diagonal commutator is

\[
[a_{1+m},a_{1-m}]
=m\,o(g)+\frac{m(m^2-1)}6xI.
\tag{13}
\]

Indeed \(a_0a=\tfrac12Tg\) gives \(o(a_0a)=-o(g)\), and the only other singular products are \(g\) and \(a_3a=x\mathbf1\). Trace cyclicity across the two different grades therefore gives

\[
\operatorname{Tr}_V
(a_{1-m}a_{1+m})q^{L_0-n}
=\frac{q^m}{1-q^m}
\left(mF_g+\frac{m(m^2-1)}6xZ\right).
\tag{14}
\]

Substituting in (6), with all oscillator returns retained, proves

\[
\boxed{
H_a
=F_{a_{-1}a}
-\frac{13-E_2}{12}F_g
-\frac{x}{720}(E_4+10E_2-11)Z.
}
\tag{15}
\]

This is the ordinary-mode version of the diagonal Zhu two-point recursion. Its normalization can also be read from [Matsuo, arXiv:math/0007169v1, §5, equations (5.3)–(5.6)](https://arxiv.org/html/math/0007169v1#S5): that source uses \(E_2^{\mathrm{old}}=-E_2/12\), \(E_4^{\mathrm{old}}=E_4/720\), and the square-bracket state corrections. The derivation (6), (13), (14) fixes every ordinary-mode contact directly, without a large-symmetry assumption or a projection of the full trace source.

## The exact weight-four primary

Put

\[
\mu=\mu(a,a)=g-\frac{4x}{c}\omega
=g-\frac{x}{6n}\omega\in\mathcal P_2.
\tag{16}
\]

Define the two actual Virasoro vacuum states

\[
U=L_{-2}^2\mathbf1,\qquad W=L_{-4}\mathbf1.
\]

The following is an actual weight-four primary:

\[
\boxed{
\begin{aligned}
p_4(a)={}&a_{-1}a
-\frac{22L_{-2}+(3c/4)T^2}{5c+44}\,\mu\\
&-x\left(
\frac{44}{c(5c+22)}U
+\frac6{5c+22}W
\right),
\qquad T=L_{-1}.
\end{aligned}
}
\tag{17}
\]

There is no symmetrization denominator in the diagonal source \(a_{-1}a\). The displayed descendant denominators remain essential.

For a direct proof, the positive-mode actions on the source are

\[
L_1(a_{-1}a)=\frac32Tg,\qquad
L_2(a_{-1}a)=4g,\qquad
L_3(a_{-1}a)=0,\qquad
L_4(a_{-1}a)=6x\mathbf1.
\tag{18}
\]

On the level-two descendants of the primary \(\mu\),

\[
\begin{array}{c|cc}
&L_{-2}\mu&T^2\mu\\ \hline
L_1&3T\mu&10T\mu\\
L_2&(8+c/2)\mu&12\mu
\end{array}
\tag{19}
\]

and on the vacuum states,

\[
\begin{array}{c|cc}
&U&W\\ \hline
L_1&3T\omega&5T\omega\\
L_2&(8+c)\omega&6\omega\\
L_4&3c\mathbf1&5c\mathbf1.
\end{array}
\tag{20}
\]

The \(L_3\) actions in (19)–(20) vanish; higher positive modes vanish by weight. Solving these two small descendant systems gives exactly (17), and all positive modes kill \(p_4(a)\).

For \(c=24n\), formula (17) is

\[
p_4(a)=a_{-1}a
-\frac{11L_{-2}+9nT^2}{2(30n+11)}\mu
-x\left(
\frac{11}{12n(60n+11)}U
+\frac3{60n+11}W
\right).
\tag{21}
\]

Thus the primary descendant has an explicit factor of two, and the conformal descendant has the \(12n\) factor. Dropping either contribution would change the desired dyadic arithmetic.

## The full trace comparison with the primary remainder

For a weight-two primary \(v\), the ordinary descendant trace identities are

\[
F_{T^2v}=6F_v,\qquad
F_{L_{-2}v}
=\left(\theta+n+\frac{13}{6}-\frac{E_2}{6}\right)F_v.
\tag{22}
\]

The second follows from normal ordering with the stress tensor and the primary commutator; equivalently it is the Serre-derivative relation after the ordinary-coordinate correction. The required vacuum traces are

\[
\begin{aligned}
F_W&=3(\theta+n)Z,\\
F_U&=\left[
\theta^2+\left(2n+\frac{13}{6}-\frac{E_2}{6}\right)\theta
+n^2+2n-\frac n{60}+\frac n{60}E_4
\right]Z.
\end{aligned}
\tag{23}
\]

For example,

\[
o(U)=L_0^2+2L_0+2\sum_{m\geq1}L_{-m}L_m,
\]

and the Virasoro commutator evaluates the last trace, proving (23) with its vacuum contact intact.

Substitute (21)–(23) into (15). The constant ordinary-coordinate corrections cancel, giving

\[
\boxed{
\begin{aligned}
H_a={}&F_{p_4(a)}
+\frac{11\theta F_\mu+5nE_2F_\mu}{2(30n+11)}\\
&+\frac{x}{12n(60n+11)}
\left(11\theta^2Z+10nE_2\theta Z-n^2E_4Z\right).
\end{aligned}
}
\tag{24}
\]

The term \(F_{p_4(a)}\) is retained. In a special high-symmetry situation it may vanish, but the target assumes no such condition. Formula (24) is an identity for the actual products in every target under consideration.

Let \(d_r=\dim V_r\), and set

\[
\begin{aligned}
\mathcal U_n(\mu)
&=\sum_{r=1}^n\sigma_1(r)
\operatorname{Tr}_{V_{n-r}}o(\mu),\\
\mathcal C_n
&=nD+
240\sum_{r=1}^n
\left(n\sigma_3(r)-r\sigma_1(r)\right)d_{n-r}.
\end{aligned}
\tag{25}
\]

These are finite lower-grade traces and dimensions. Since \(\mu\) is primary, \(\operatorname{CT}F_\mu=0\) by (3). Also \(\operatorname{CT}\theta F=0\) for every Laurent series. Thus (24) gives the exact critical trace

\[
\boxed{
\operatorname{Tr}_{V_n}a_1^2
=\operatorname{Tr}_{V_n}o(p_4(a))
-\frac{60n}{30n+11}\mathcal U_n(\mu)
-\frac{x\,\mathcal C_n}{12(60n+11)}.
}
\tag{26}
\]

Combining this with (8) is the full holomorphic quadratic constraint. No coefficient in (26) has been declared integral merely because its associated state exists over \(K\).

## The odd-\(n\) dyadic constraint

Assume now that \(n\) is odd, and choose an integral primary \(a\) with \(x=B(a,a)\in2R\). The scalar \(6n\) has two-adic valuation one. It follows that

\[
\mu=g-\frac{x}{6n}\omega\in S_2\cap\mathcal P_2.
\tag{27}
\]

Consequently \(\mathcal U_n(\mu)\in R\). Formula (21) also gives

\[
2p_4(a)\in S_4,
\tag{28}
\]

because \(30n+11\) and \(60n+11\) are dyadic units, and \(x/(6n)\in R\). The assertion is about \(2p_4(a)\); the unscaled primary is not assumed integral.

The lower-grade coefficient in (26) satisfies

\[
\frac{60n}{30n+11}\mathcal U_n(\mu)\in4R,
\qquad
\mathcal C_n-nD\in16R.
\tag{29}
\]

Multiplying the second inclusion by \(x/[12(60n+11)]\), with \(x\in2R\), leaves an element of \(8R\). Equation (26), together with (8), therefore gives the congruence in \(K/2R\)

\[
\operatorname{Tr}_{V_n}o(p_4(a))
\equiv\frac{nD}{12(60n+11)}B(a,a)\pmod{2R}.
\]

If \(D\equiv2\pmod4\), write \(D=2d\) with \(d\) odd. Then the right side of (1) belongs to \(R\), and its coefficient of \(x/2\) is

\[
\frac{nd}{3(60n+11)}\equiv1\pmod{2R}.
\]

Hence a hypothetical target counterexample on this branch must satisfy

\[
\boxed{
\operatorname{Tr}_{V_n}o(p_4(a))\in R,
\qquad
\operatorname{Tr}_{V_n}o(p_4(a))
\equiv\frac{B(a,a)}2\pmod{2R}
\quad(a\in S_2\cap\mathcal P_2).
}
\tag{30}
\]

This is a quadratic relation in the actual primary input \(a\). In an integral source with \(B(a,a)/2\) a unit, its weight-four primary trace in (30) would be odd. Such a vector cannot occur in the canonical replacement \(M=R\omega+2S_2\), whose norms lie in \(4R\). On that particular source, (30) only says that the primary trace is even. Also \(a_1a\in2S_2\) for \(a\in M\), so \(\mu\in2S_2\) when \(n\) is odd, and (21) places \(p_4(a)\) in the unshrunk \(S_4\). The elementary primal parity test consequently does not reach the marked dual class.

The divided operation constructed below retains more information on the original source \(S_2\).

## The modular term that survives

Zhu modularity makes \(F_{p_4(a)}\) a weakly holomorphic modular form of weight four for the full modular group. A primary is homogeneous for the square-bracket grading as well. The scalar multiplier is trivial because \(V\) is holomorphic and \(c=24n\); see [Mason–Tuite, *Vertex operators and modular forms*, Theorem 9.3](https://library.slmath.org/books/Book57/files/40mason.pdf).

Its vacuum trace vanishes, and \(V_1=0\). Therefore its pole order at the cusp is at most \(n-2\). For \(n\geq2\),

\[
F_{p_4(a)}=E_4\,P_a(j),
\qquad \deg P_a\leq n-2.
\tag{31}
\]

Indeed a full-group weight-four form vanishes at the order-three elliptic point, so division by \(E_4\) produces a modular function holomorphic away from the cusp, hence a polynomial in \(j\). For \(n=1\), the form is a weight-four cusp form and is zero; in the present \(V_1=0\) branch the critical dimension is then already zero.

The pole data in (31) leave a possible multiple of \(E_4\), whose constant coefficient is nonzero. Thus holomorphic one-point modularity does not by itself discard the critical trace appearing in (26) or (30). The coefficient is fixed by the actual OPE of \(V\), not arbitrary within one VOA, but no supplied theorem forces its needed parity. Keeping this specific state and its trace is more precise than replacing the two-point function by a scalar multiple of \(B\).

## The Griess tensor in the odd charged return

For \(a,b\in\mathcal P_2\), extend (16) bilinearly:

\[
\mu(a,b)=a_1b-\frac{B(a,b)}{6n}\omega.
\tag{32}
\]

The [first odd charged coefficient](twist-cubic-operation.md#the-first-odd-charged-coefficient) has a genuine intermediate \(\mathcal P_2\) contribution proportional to

\[
B(c,a_1b)=B(c,\mu(a,b)),
\qquad c\in\mathcal P_2.
\tag{33}
\]

Its return through the original intermediate pairing therefore uses the actual tensor \(B(\mu(a,b),\mu(a',b'))\). The removed conformal part is exactly

\[
\boxed{
B(\mu(a,b),\mu(a',b'))
=B(a_1b,a'_1b')
-\frac{B(a,b)B(a',b')}{3n}.
}
\tag{34}
\]

There is a related finite Griess trace identity. Let \(L_a=a_1|_{V_2}\), and let \(\mu_a\) be \(b\mapsto\mu(a,b)\) on \(\mathcal P_2\). Relative to (2), \(L_a\omega=2a\) and its conformal component on \(b\in\mathcal P_2\) is \(B(a,b)\omega/(6n)\). Multiplying these two block matrices gives

\[
\boxed{
\operatorname{Tr}_{V_2}(L_aL_b)
=\operatorname{Tr}_{\mathcal P_2}(\mu_a\mu_b)
+\frac{2}{3n}B(a,b).
}
\tag{35}
\]

Equations (34)–(35) retain the conformal contacts in the actual first odd return. The full operators \(L_a,L_b\) preserve an integral grade-two seed when \(a,b\) are integral. Their projected operators \(\mu_a,\mu_b\) need not preserve the primary lattice, because the projection in (32) has its stated denominator. Nor are the outer traces in grades two and \(n\) silently identified. The two-point relation (26) and the odd charged return involve the same original product tensor, but their complete scalar comparison remains additional work.

## An integral divided primary operation

There is a stronger source operation for every \(n\geq1\), with no odd-\(n\) or hypothetical-failure premise. For \(s\in S_2\), put

\[
h=B(\omega,s),\qquad z=B(s,s),\qquad
g=s_1s,\qquad
A=30n+11,\qquad C=60n+11.
\tag{36}
\]

Both \(A\) and \(C\) are dyadic units. In the generic fiber,

\[
a_s=2s-\frac{h}{6n}\omega
\tag{37}
\]

is primary: \(L_1s=0\) because \(V_1=0\), \(L_2s=h\mathbf1\), and \(L_2\omega=12n\mathbf1\). It need not be an integral state. Apply the actual projection (21) to it and define

\[
b_4(s)=\frac12p_4(a_s).
\tag{38}
\]

The cancellation in the following formula is the substantive integrality statement:

\[
\boxed{
\begin{aligned}
b_4(s)={}&2s_{-1}s
-\frac{10h}{A}L_{-2}s
+\frac{3h}{A}T^2s
-\frac{11}{A}L_{-2}g
-\frac{9n}{A}T^2g\\
&+\frac{25h^2+55z}{AC}U
-\frac{15h^2+33z}{AC}W.
\end{aligned}
}
\tag{39}
\]

Every coefficient of an actual state operation in (39) belongs to \(R\). Therefore

\[
\boxed{b_4(s)\in S_4\cap\mathcal P_4\qquad(s\in S_2).}
\tag{40}
\]

Primarity follows from (38), while integrality follows from (39), without putting the fractional auxiliary input (37) in the seed.

To derive (39), write \(r=-h/(6n)\), so \(a_s=2s+r\omega\). Since all weight-two states are quasiprimary,

\[
s_{-1}\omega=\omega_{-1}s=L_{-2}s,\qquad
s_1\omega=\omega_1s=2s.
\]

Thus \(a_{s,-1}a_s=4s_{-1}s+4rL_{-2}s+r^2U\), and

\[
\mu(a_s,a_s)=
4g+8rs+\left(4r^2-\frac{2z}{3n}\right)\omega.
\]

Substituting these expressions into (21), dividing by two, and combining the two conformal descendant coefficients gives

\[
\frac{900n^2r^2+55z}{AC}U
-\frac{540n^2r^2+33z}{AC}W.
\]

Replacing \(r\) by \(-h/(6n)\) gives (39); the coefficients \(900n^2r^2=25h^2\), \(540n^2r^2=15h^2\), \(60nr=-10h\), and \(-18nr=3h\) contain no denominator \(n\).

Equivalently, \(b_4(s)\) is twice the primary component of \(s_{-1}s\). The terms involving one conformal vector in \(a_{s,-1}a_s\) are Virasoro descendants and have zero primary component. This interpretation is not an assertion that the primary projector itself preserves the seed.

## Full trace congruence and its modular parity

Reduce (39) modulo \(2S_4\). The terms \(T^2s\) and \(T^2g\) are even because \(T^2=2T^{[2]}\) and divided translation preserves \(S\). The odd denominators \(A,C\) reduce to one. Consequently

\[
\boxed{
b_4(s)\equiv
-L_{-2}g+(h^2+z)(U+W)
\pmod{2S_4}.
}
\tag{41}
\]

The zero modes of the two vacuum states obey

\[
o(U)+o(W)=L_0^2+5L_0+
2\sum_{m\geq1}L_{-m}L_m.
\]

Its trace is even in every grade: on \(V_r\), the first two terms have the even integer scalar \(r^2+5r\), and every remaining trace has a factor two.

For \(g=s_1s\), the exact identities are \(L_1g=0\) and \(L_2g=2z\mathbf1\). The same stress-tensor normal-order calculation as in (22) gives

\[
F_{L_{-2}g}
=\left(\theta+n+2+4\sum_{r\geq1}\sigma_1(r)q^r\right)F_g
+\frac{2z}{3}
\sum_{r\geq1}(\sigma_3(r)-\sigma_1(r))q^r\,Z.
\]

Each integer \(\sigma_3(r)-\sigma_1(r)\) is divisible by six, since every \(d^3-d\) is divisible by six. The last series therefore lies in \(4R((q))\). Taking the trace of (41) proves

\[
\boxed{
F_{b_4(s)}
\equiv-(\theta+n)F_{s_1s}\pmod{2R((q))}.
}
\tag{42}
\]

This is a congruence of actual graded one-point functions. In particular, its coefficient at \(q^{r-n}\) can be nonzero modulo two only when the physical grade \(r\) is odd. The primary trace of \(b_4(s)\) is even on every even grade.

At the critical coefficient, (3) gives

\[
\operatorname{Tr}_{V_n}o(g)=\frac D6z.
\]

This scalar is integral because \(g\in S_2\). Therefore (42) gives

\[
\boxed{
\operatorname{Tr}_{V_n}o(b_4(s))
\equiv-\frac{nD}{6}B(s,s)\pmod{2R}.
}
\tag{43}
\]

For odd \(n\) and \(D\equiv2\pmod4\), the multiplier \(-nD/6=-n(D/2)/3\) is congruent to one modulo \(2R\). Thus the integral primary operation has the characteristic trace

\[
\operatorname{Tr}_{V_n}o(b_4(s))
\equiv B(s,s)\pmod{2R}.
\tag{44}
\]

This retains the norm parity of the original seed, which the four-even replacement \(M\) had lost in the undivided test (30). It does not assert that the original seed has an odd norm, or that the trace in (44) vanishes.

There is also an exact modular consequence. By (40), \(F_{b_4(s)}\) is an integral weight-four one-point function with pole order at most \(n-2\). For \(n\geq2\), write

\[
F_{b_4(s)}=E_4P_s(j),\qquad P_s\in R[j],
\qquad \deg P_s\leq n-2.
\tag{45}
\]

Integrality of the polynomial coefficients follows successively from the integral \(q\)-expansions of \(E_4,j\) and their unit leading coefficients. Modulo two, \(E_4\equiv1\), \(\theta E_4\equiv0\), and \(\theta j\equiv j\). The support restriction in (42) gives

\[
\theta F_{b_4(s)}\equiv(n+1)F_{b_4(s)}\pmod2,
\]

so \(P_s\) has only powers \(j^k\) with \(k\equiv n+1\pmod2\). In particular,

\[
\begin{cases}
P_s(j)\bmod2\in(R/2R)[j^2],&n\ \text{odd},\\
P_s(j)\bmod2\in j(R/2R)[j^2],&n\ \text{even}.
\end{cases}
\tag{46}
\]

For odd \(n\), only even \(q\)-exponents survive, but a constant term remains permitted. The form \(E_4\equiv1\pmod2\) already exhibits that allowed constant. Thus this additional modular restriction does not supply the missing vanishing.

## Remaining relation

The marked trace class \(t_n=[\tau_n]\) still obeys

\[
nq(t_n)=\frac{n^2D^2}{24}\bmod R,
\]

and its vanishing is the target. The positive result here is the integral quadratic primary operation (39)–(40), its full graded trace congruence (42), and its critical characteristic relation (44) on the unresolved branch. The earlier two-point formula (26) explains the primary remainder and descendant contacts from which that operation was obtained. The derivation uses the full trace identity (3), an integral characteristic-polynomial coefficient, actual normal-ordered returns, and every Virasoro descendant contact.

No argument has yet turned (42) or (44) into \(nq(t_n)=0\). Such a step would require an additional relation controlling the critical trace of these integral weight-four primaries, together with a justified contraction through the original primary discriminant. The surviving \(E_4\) constant term and the projection contacts identify where that information must enter; they are not set to zero by the current calculation.
