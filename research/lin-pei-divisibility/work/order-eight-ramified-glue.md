# Quadratic trace for a ramified glue coordinate

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this continuation, and the Markdown style skill is applied. This note strengthens the [complement-glue seed theorem](order-eight-complement-glue.md) when a Gaussian Smith exponent is one. The proof estimates a quadratic trace on the actual canonical square orbifold, including its selected fourth-twisted sector.

## Result

Let \(L\) be positive definite even unimodular of rank \(24n\), and let \(g=\widehat\nu e^{2\pi i h_0}\) have actual order eight and type zero, with \(\nu\) of order eight and \(h\) fixed by \(\nu\). Assume that

\[
K=L^\nu\ne0,\qquad N=L\cap\ker(\nu+1)
\]

both have full bilinear pairing content eight. Put

\[
r=\operatorname{rk}K=\operatorname{rk}N,\qquad
Q=L^{\nu^4},\qquad \mathcal D=Q^*/Q.
\]

The group \(\mathcal D\) is an \(\mathbb F_2\)-vector space with an induced \(\nu\)-action. Define the intrinsic integer

\[
b_1=\dim_{\mathbb F_2}\mathcal D+2r
-2\operatorname{rank}_{\mathbb F_2}(\nu-1:\mathcal D\longrightarrow\mathcal D).
\tag{1}
\]

Write \(U=V_L^{\operatorname{orb}(g^2)}\) and \(W=V_L^{\operatorname{orb}(g)}\). Then

\[
\boxed{
b_1>0\quad\Longrightarrow\quad12\mid n\dim W_n
\qquad\text{for every }n.
}
\tag{2}
\]

More precisely,

\[
\boxed{
b_1>0,\quad4\nmid n
\quad\Longrightarrow\quad
24\mid\dim U_n,\qquad12\mid\dim W_n.
}
\tag{3}
\]

The case \(4\mid n\) in (2) uses the existing general order-eight divisor three; this note does not assert \(24\mid\dim U_n\) in that case. The hypothesis \(b_1>0\) is stronger than nontrivial complement glue: glue consisting entirely of Smith exponents two remains outside this theorem.

## Intrinsic coordinate and defect

Use the [integral local decomposition](order-eight-complement-glue.md#local-discriminant)

\[
L\otimes\mathbb Z_2=M\perp T,\qquad
M\cong\mathbb Z_2[C_8]^r,
\]

where \(T\) has only \(\Phi_4\) and \(\Phi_8\) rational constituents. Let \(V_4\) be its \(\Phi_4\)-space and put \(A=T\cap V_4\). Then

\[
\pi_4T=A^*,\qquad 2A^*\subseteq A,
\qquad Q\otimes\mathbb Z_2=M^{\nu^4}\perp A.
\tag{4}
\]

With \(O=\mathbb Z_2[i]\), multiplication by \(i\) equal to \(\nu\) on \(V_4\), and \(\pi=1+i\), choose an \(O\)-basis of \(A^*\) in which

\[
A=\bigoplus_j\pi^{a_j}Ou_j,
\qquad a_j\in\{0,1,2\}.
\tag{5}
\]

Let \(b_1\) and \(b_2\) count the exponents one and two. Each quotient \(O/\pi^{a_j}\) contributes one Jordan block of size \(a_j\) for \(\nu-1\) over \(\mathbb F_2\). The regular summand contributes \(r\) blocks of size four: its fourth-fixed discriminant is equivariantly \(\mathbb F_2[C_4]^r\). Consequently

\[
\dim\mathcal D=4r+b_1+2b_2,\qquad
\operatorname{rank}(\nu-1\mid\mathcal D)=3r+b_2.
\]

This proves (1), so the existence of an exponent one is independent of the choice of local splitting.

Write \(\gamma=u-r\), where \(u\) is the primitive-eighth multiplicity, and \(e=\dim\mathcal D-4r=b_1+2b_2\). The [structural defect bounds](order-eight-even-fixed-form.md#module-bound-and-defect) give

\[
e\in2\mathbb Z_{\ge0},\qquad
\gamma\in2\mathbb Z_{\ge0},\qquad
e\le2\gamma,\qquad
D_4=2^{2\gamma-e/2}\ge2^\gamma.
\]

Thus \(b_1>0\) implies \(e\ge2\), \(\gamma\ge2\), and

\[
D_4\ge4.
\tag{6}
\]

For \(4\nmid n\), the [actual type and odd-sector bounds](order-eight-content-eight.md#structural-input-and-exact-phase) also give

\[
D_2\ge16,\qquad E\in16\mathbb Z,
\tag{7}
\]

where \(E\) is the total grade-\(n\) contribution of the four odd canonical sectors of the order-eight action. These bounds include the characteristic shift cancelling possible lift doubling.

## Quadratic state

Choose \(j\) with \(a_j=1\), and let \(E_j\) be the corresponding coordinate projection on \(A^*\). Set

\[
P_0=\pi E_j\quad\text{on }V_4,
\qquad P_0=0\quad\text{on }M\text{ and the primitive-eighth space of }T.
\]

The [Smith-coordinate construction](order-eight-complement-glue.md#integral-endomorphism) proves

\[
P_0(T)\subseteq A,\qquad
P_0\nu=\nu P_0,\qquad
\operatorname{Tr}P_0=2,
\]

\[
B(\lambda,P_0\lambda)\in2\mathbb Z_2\quad(\lambda\in Q),
\qquad
B(\lambda,P_0\lambda)\in\mathbb Z_2\quad(\lambda\in L).
\tag{8}
\]

To obtain an actual rational Heisenberg state, consider the affine space over \(\mathbb Q\) of endomorphisms commuting with \(\nu\), supported on the entire global \(\Phi_4\)-space, and having trace two. This space has the \(\mathbb Q_2\)-point \(P_0\). Its defining equations are rational and linear, so Gaussian elimination gives a rational point, and its rational points are dense in its two-adic points. Choose a rational point \(P\) such that

\[
\delta=P-P_0\in4\operatorname{End}_{\mathbb Z_2}(L\otimes\mathbb Z_2).
\]

Then \(P\) is two-adically integral, has trace two, annihilates \(F=L^{\nu^2}\), and retains both momentum congruences in (8). Its support may include the global \(\Phi_4\)-part of \(M\); only its support on the entire global \(\Phi_4\)-space will be used below. Since \(\mathcal D\) has exponent two, \(2x\in Q\) for every \(x\in Q^*\), and

\[
B(x,\delta x)=\frac14B(2x,\delta(2x))\in\mathbb Z_2.
\]

The original operator has \(P_0(A^*)\subseteq A\), so \(B(x,P_0x)\in\mathbb Z_2\). Therefore \(B(x,Px)\in\mathbb Z_2\) for every \(x\in Q^*\), as also required in the fourth twist.

Let \(P^*\) be the adjoint for \(B\), and put

\[
S=P+P^*,\qquad S=S^*,\qquad
S\nu=\nu S,\qquad \operatorname{Tr}S=4.
\tag{9}
\]

Both \(P\) and \(S\) are rational and integral over \(\mathbb Z_2\), by unimodularity. The associated quadratic Heisenberg state \(a_S\) has the [established normalization](lattice-order-nine-shift-quadratic.md#actual-sector-and-quadratic-identity), so its zero mode has momentum term

\[
\frac12B(p,Sp)=B(p,Pp)
\tag{10}
\]

and oscillator action induced by \(S\), with each mode weighted by its energy. Its untwisted vacuum term is zero. Since \(S\) commutes with \(\nu\), the state is fixed by \(g\) and belongs to the common untwisted invariant subalgebra of \(U\) and \(W\).

The state

\[
a_S-\frac{\operatorname{Tr}S}{24n}\omega
\]

is primary of weight two. Its one-point trace on the holomorphic VOA \(U\) is a scalar weakly holomorphic modular form of weight two, whose constant coefficient is zero by the [reviewed residue argument](trace-review.md#coefficient-identity). The [primary-backed quadratic identity](lattice-order-nine-shift-quadratic.md#actual-sector-and-quadratic-identity) therefore gives

\[
\boxed{
\operatorname{Tr}_{U_n}o(a_S)
=\frac{\operatorname{Tr}S}{24}\dim U_n
=\frac{\dim U_n}{6}.
}
\tag{11}
\]

It remains to prove that the left side belongs to \(4\mathbb Z_2\) when \(4\nmid n\).

## Untwisted invariant part

Write

\[
Z_j=\operatorname{Tr}_{V_L}(g^j q^{L_0-n}),\qquad
O_0=\eta(\tau)^{-24n},
\]

and let \(B_j\) be the momentum contribution to the same trace with \(o(a_S)\) inserted. Since \(P\) annihilates \(F=L^{\nu^2}\),

\[
B_2=B_6=0.
\]

For the other two insertions, let \(\Theta_Q\) and \(\Theta_{\mathrm{out}}\) be the theta sums weighted by \(B(\lambda,P\lambda)\), over \(Q\) and \(L\setminus Q\), respectively. The [complete signed-orbit argument](order-eight-complement-glue.md#signed-orbit) applies to this rational \(P\): a nonzero weight requires a nonzero global \(\Phi_4\)-component, so each weighted orbit in \(Q\) has size at least four and even weight. Outside \(Q\), a nonzero \(\Phi_8\)-component is also present. No power of \(\nu\) acts as minus one on both components, so each signed orbit has size sixteen. Consequently

\[
\Theta_Q\in8\mathbb Z_2[[q]],\qquad
\Theta_{\mathrm{out}}\in16\mathbb Z_2[[q]].
\tag{12}
\]

The actual fourth phase is \(\psi_4\in\{1,-1\}\), invariant under \(\nu\) and negation. Replacing it by one changes each weighted \(Q\)-orbit by a multiple of sixteen. The fourth and ordinary oscillator factors satisfy \(O_4/O_0\equiv1\pmod8\), as in the [primitive-moment calculation](order-eight-primitive-moment.md#phase-and-oscillator). Hence

\[
B_0+B_4
\equiv O_0(\Theta_{\mathrm{out}}+2\Theta_Q)
\equiv0\pmod{16\mathbb Z_2((q))}.
\]

The actual \(g^2\)-invariant projection divides this sum by four. Its momentum trace is therefore four-divisible.

For the oscillator contribution, put

\[
\mathcal A(q)=\sum_{m\ge1}\frac{m q^m}{1-q^m},\qquad
\mathcal H(q)=\sum_{m\ge1}\frac{m q^m}{1+q^m}.
\]

On the support of \(S\), the powers \(g^0,g^4\) act as \(+1\), and \(g^2,g^6\) act as \(-1\). Also \(Z_2=Z_6\), by the actual square phase and the equality of the inverse oscillator determinant products. The projected oscillator trace is consequently

\[
\mathcal A(q)(Z_0+Z_4)-2\mathcal H(q)Z_2.
\tag{13}
\]

The required unweighted congruences are

\[
Z_0+Z_4\equiv2O_0\pmod4,
\qquad Z_2\equiv O_0\pmod2.
\tag{14}
\]

For the first, every momentum outside \(Q\) has a signed orbit of size at least eight, so its unweighted contribution vanishes modulo four. On \(Q\), replacing the sign \(\psi_4\) by one changes an antipodal pair by a multiple of four; the zero vector has phase one. The oscillator ratio is one modulo eight, and \(\Theta_Q^{\mathrm{unweighted}}\equiv1\pmod2\). These statements prove the first congruence. For the second, the square fixed-momentum theta series is one modulo two by antipodal pairing, and its phase is \(\pm1\). The integral matrix \(\nu^2\) has characteristic polynomial \((X-1)^{24n}\) modulo two, so its oscillator determinant product agrees with the ordinary one modulo two. This proves the second congruence, retaining the common prefactor \(q^{-n}\).

Since \(\mathcal H\equiv\mathcal A\pmod2\), equations (13)–(14) make the oscillator trace four-divisible coefficientwise. Together with (12), this proves

\[
\operatorname{Tr}_{(Y_{00})_n}o(a_S)\in4\mathbb Z_2.
\tag{15}
\]

## Primitive square sector

Put \(\sigma=g^2\). Use its canonical order-four labels \(Y_{a,j}\), so

\[
U=Y_{00}\oplus Y_{10}\oplus Y_{20}\oplus Y_{30}.
\tag{16}
\]

The full integer-weight part of the \(\sigma\)-twisted module is exactly \(Y_{10}\): the canonical conformal weights are \(j/4\pmod1\), so only the zero label is integral. Similarly, the full integer-weight part of the \(\sigma^3\)-twisted module is \(Y_{30}\). There is no additional projection of either integer-weight space in (16).

All their momenta lie in the shifted \(F\)-space, which \(P\) annihilates. On the global \(\Phi_4\) Heisenberg space, \(\sigma\) and \(\sigma^3\) both act as minus one. The [twisted quadratic energy formula](lattice-order-nine-shift-quadratic.md#twisted-energy-and-denominator) therefore gives only half-integer oscillators and the vacuum term

\[
\frac{\operatorname{Tr}S}{16}=\frac14.
\]

If \(H\) is either full twisted character, its inserted trace is

\[
H\left(\frac14+2\mathcal A(q^{1/2})-4\mathcal A(q)\right).
\tag{17}
\]

The shifted lattice construction supplies uniform scalar multiplicity \(D_2\) in \(H\), with integral remaining coefficients. Equation (7) makes the vacuum contribution divisible by four, and the oscillator terms are divisible by four with room to spare. Taking the actual integer grade gives

\[
\operatorname{Tr}_{(Y_{10})_n}o(a_S),\quad
\operatorname{Tr}_{(Y_{30})_n}o(a_S)
\in4\mathbb Z_2.
\tag{18}
\]

## Selected fourth sector

The full integer part of the \(g^4=\sigma^2\)-twisted module is \(Y_{20}\oplus Y_{22}\). The selected summand \(Y_{20}\) is the \(+1\)-eigenspace of the canonical \(\sigma\)-action at integer grade. That action has square one there, as follows from the canonical weights \(q(2,j)=j/2\pmod1\).

The actual fourth-twisted momentum coset is \(Q^*-z\), where \(z=\kappa/4\) lies in the fixed \(K\)-space. The rational approximation above preserves integral momentum weight on \(Q^*\). Since \(Pz=0\) and the image of \(P\) is orthogonal to \(K\), the same holds on the shifted coset:

\[
B(p,Pp)\in\mathbb Z_2
\qquad(p\in Q^*-z).
\tag{19}
\]

A nonzero momentum weight requires a nonzero \(\Phi_4\)-component. The \(\nu^2\)-orbit of such a momentum has size two. At a fixed integer grade, the canonical \(\sigma\)-action interchanges the two momentum blocks and has square one. Its \(+1\)-eigenspace consequently has the dimension of one entire momentum block, retaining its factor \(D_4\). The insertion in (19) is the same scalar on both blocks.

The orbit of \(\nu p\) is distinct from the orbit of \(p\): multiplication by \(i\) cannot equal either \(+1\) or \(-1\) on a nonzero \(\Phi_4\)-component. The canonical action of \(g\) identifies the selected spaces on these two orbits and preserves their momentum weight. Their combined selected contribution therefore belongs to \(2D_4\mathbb Z_2\subseteq8\mathbb Z_2\), by (6). This argument also covers zero \(N\)-charge; it needs no additional antipodal orbit. The zero-weight stratum contributes nothing.

The oscillator term needs a separate argument. Use the entire global rational \(\Phi_4\) Heisenberg space, on which \(\sigma\) acts as minus one, and on which \(S\) has trace four. In the fourth twist these oscillators have integer modes and zero twisted vacuum contribution. For a vector space of dimension \(d\), the induced derivation satisfies

\[
\operatorname{Tr}\bigl(d\rho(S)\mid\operatorname{Sym}^k V\bigr)
=\binom{d+k-1}{k-1}\operatorname{Tr}S
\qquad(k\ge1).
\tag{20}
\]

This identity follows by differentiating the symmetric-power character and holds for every endomorphism, without diagonalizability. At each oscillator multidegree, the trace of the energy-weighted oscillator insertion is thus a multiple of four. The canonical \(\sigma\)-action on that whole multidegree is the scalar \((-1)^{\sum_m k_m}\). Selecting \(Y_{20}\) therefore tensors it with one actual eigenspace of the complementary momentum, defect and oscillator block. That complementary space has an integer dimension, so the selected oscillator trace remains in \(4\mathbb Z_2\).

In particular, this calculation does not replace the selected sector by half of the full fourth-twisted trace, and does not assert that an inserted defect trace retains the scalar factor \(D_4\). Combining the momentum and oscillator contributions proves

\[
\operatorname{Tr}_{(Y_{20})_n}o(a_S)\in4\mathbb Z_2.
\tag{21}
\]

## Divisibility

Assume \(4\nmid n\). Equations (15), (18), and (21) sum over the actual decomposition (16), giving

\[
\frac{\dim U_n}{6}
=\operatorname{Tr}_{U_n}o(a_S)\in4\mathbb Z_2.
\]

Thus \(8\mid\dim U_n\). The completed order-four theorem already supplies \(6\mid\dim U_n\), so

\[
24\mid\dim U_n.
\]

The [exact order-eight tower](lattice-order-eight-defect.md#exact-intermediate-obstruction) gives

\[
2\dim W_n\equiv\dim U_n+3E\pmod{24}.
\]

Equation (7) makes \(3E\) divisible by twenty-four. Hence \(12\mid\dim W_n\), proving (3). If \(4\mid n\), the [general order-eight theorem](lattice-order-eight.md#result-and-scope) gives \(3\mid\dim W_n\), which is sufficient for \(12\mid n\dim W_n\). This proves (2) for every \(n\).

## Review

The integral Smith-coordinate operator and its ordinary seed moment were independently checked in the complement-glue theorem. The author, supervising order-four reviewer, and arithmetic reviewer separately checked the quadratic normalization, untwisted oscillator cancellation, primitive half-mode vacuum, and selected fourth-sector argument before this note was assembled. The supervising reviewer and arithmetic reviewer passed complete reads of the revised saved proof. A separate fresh reviewer and the outside square_projection reviewer independently passed the final rational affine approximation, the exponent-two denominator bound on \(Q^*\), the signed-orbit congruences with global \(\Phi_4\) support, and both selected fourth-sector contributions. The research lead independently rederived the complete saved proof and checked the inherited shift and phase conventions. The selected fourth-oscillator proof uses the full symmetric-power trace in (20), preserving the canonical projection. All local reference files and heading anchors resolve. No finite lattice sampling is used. Final review status: **PASS**.
