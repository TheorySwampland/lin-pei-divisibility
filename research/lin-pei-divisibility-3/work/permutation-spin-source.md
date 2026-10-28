# Permutation fermionization and its Ramond source

Research date: 2026-10-28. This note constructs the actual transposition fermionization, retains its full Ramond module, and records what its odd zero mode does and does not imply. The entry and input authority were read in full. No unitarity, integral VOA order, independent review, or family divisibility survey is used.

The construction is available, but its Ramond critical superdimension is not the original coefficient. For odd \(n\ge3\), the electric critical summand is strictly larger than the magnetic summand carrying \(V_n\), and the Ramond supertrace has an unavoidable pole. The magnetic invariant form is the original symmetric seed form. These facts rule out extracting the desired parity from an invertible odd zero mode, a constant Ramond index, or the canonical duality of this construction.

## Actual extension

Let \(V\) satisfy the target hypotheses, let \(c=24n\), and write

\[
f(\tau)=\operatorname{Tr}_V q^{L_0-n}
=\sum_{r\ge0}a_rq^{r-n},\qquad D=a_n.
\]

Put \(W=V\otimes V\), let \(g\) exchange the two factors, and put \(U=W^{\langle g\rangle}\). The [Barron–Dong–Mason construction, arXiv:math/9803118v2, §§2–4](https://arxiv.org/pdf/math/9803118v2) realizes the unique \(g\)-twisted module on the seed vector space \(V\), with

\[
L_0^{\mathrm{tw}}=\frac12L_0+\frac{3n}{2}.
\tag{1}
\]

Since \(4(3n/2)\equiv0\pmod2\), the transposition has type zero. Cyclic orbifold theory gives four simple currents

\[
\mathbf1=U_{00},\quad e=U_{01},\quad m=U_{10},\quad\epsilon=U_{11},
\qquad q(i,j)=\frac{ij}{2}\pmod1.
\tag{2}
\]

Here \(m\) is the integral-weight part of the twisted module and \(\epsilon\) is its half-integral-weight part. This fixes the lift convention; the seed degree \(r\) belongs to \(m\) precisely when \(r\equiv n\pmod2\). The positive twisted weight in (1) supplies the positivity hypothesis in the cyclic orbifold theorem. See [van Ekeren–Möller–Scheithauer, arXiv:1507.08142, §5 and Theorem 5.16](https://arxiv.org/pdf/1507.08142).

All four categorical dimensions are one. The current \(\epsilon\) has twist \(-1\), so its self-braiding is \(-1\). The simple-current extension theorem therefore constructs the conformal vertex operator superalgebra

\[
\boxed{S=\mathbf1\oplus\epsilon,\qquad
S^{\overline0}=\mathbf1,\quad S^{\overline1}=\epsilon,
\qquad c_S=48n.}
\tag{3}
\]

This application uses [Creutzig–Kanade–Linshaw, arXiv:1511.08754v1, Theorems 1.1–1.2](https://arxiv.org/pdf/1511.08754v1): the ribbon spin-statistics identity and the order-two extension theorem do not require unitarity.

The resulting self-dual superalgebra is also the general, unrestricted-central-charge construction of [Höhn–Möller, arXiv:2303.17190, §3.3 and Propositions 3.5, 3.7](https://arxiv.org/pdf/2303.17190). Only that construction is used; its later small-central-charge classification is irrelevant here.

The \(\epsilon\)-orbits are \(\{\mathbf1,\epsilon\}\) and \(\{e,m\}\). Their monodromies with \(\epsilon\) are respectively \(+1\) and \(-1\). Thus the first orbit gives the sole untwisted simple supermodule, up to parity reversal, while the second gives the Ramond module

\[
\boxed{R=e\oplus m.}
\tag{4}
\]

We choose \(e\) even and \(m\) odd; reversing this choice changes only the sign of every Ramond supertrace. There is no fixed simple-current orbit and no additional parity doubling. In particular \(R\) is a module of matrix type: an odd supermodule endomorphism would restrict to a \(U\)-homomorphism between the inequivalent simples \(e,m\), and hence vanish. The lifting framework is the induction construction in the same simple-current paper; the two orbit and monodromy computations here determine it completely.

The parity-stable Ramond convention is the one in [Creutzig–Duncan–Riedler, arXiv:1704.03678v1, §2.1](https://arxiv.org/pdf/1704.03678v1). Here “Ramond” means parity-twisted and does not assume a chosen superconformal vector.

For odd \(n\), the seed vacuum lies in \(\epsilon\). It supplies an actual odd primary

\[
b\in S_{3n/2},\qquad h_b=\frac{3n}{2}.
\tag{5}
\]

For \(n>1\), there is no state in \(S_{3/2}\): the even part has integer weight and the odd part begins at \(3n/2\). The existence of (5) therefore does not supply an \(N=1\) supercurrent.

## Full trace and critical space

Every character below uses the same vacuum shift \(c_S/24=2n\). The exact four projections are

\[
\begin{aligned}
\operatorname{ch}\mathbf1&=\frac12\bigl(f(\tau)^2+f(2\tau)\bigr),\\
\operatorname{ch}e&=\frac12\bigl(f(\tau)^2-f(2\tau)\bigr),\\
\operatorname{ch}m&=\frac12\left(f(\tau/2)+f((\tau+1)/2)\right),\\
\operatorname{ch}\epsilon&=\frac12\left(f(\tau/2)-f((\tau+1)/2)\right).
\end{aligned}
\tag{6}
\]

The second twisted trace already contains its vacuum phase:

\[
f((\tau+1)/2)=\sum_{r\ge0}(-1)^{r-n}a_rq^{(r-n)/2}.
\tag{7}
\]

Consequently the full Ramond supertrace is

\[
\boxed{I_R(\tau)=\frac12\left(f(\tau)^2-f(2\tau)
-f(\tau/2)-f((\tau+1)/2)\right).}
\tag{8}
\]

Put \(A_2=\operatorname{CT}f^2\). At the critical conformal weight \(2n\), equation (1) identifies the magnetic summand with the actual seed space \(V_n\), but (4) gives

\[
R_{2n}=E\oplus M,\qquad
M=m_{2n}=V_n,\qquad
\dim E=\frac{A_2-D}{2},\qquad \dim M=D.
\tag{9}
\]

Thus

\[
\operatorname{CT} I_R=\frac{A_2-3D}{2}.
\tag{10}
\]

Discarding \(E\) would discard a nonzero part of the actual Ramond module. It is not a parity-stable restriction for the odd fields of \(S\).

For odd \(n\ge3\), there is a uniform strict inequality

\[
\boxed{\dim E-\dim M\ge3.}
\tag{11}
\]

Indeed, the coefficient \(A_2\) contains the middle term \(D^2\) and the two distinct vacuum–\(V_{2n}\) terms, so \(A_2\ge D^2+2a_{2n}\). The vacuum Virasoro module at \(c=24n>1\) has only its vacuum translation null relation. Hence the four distinct partitions

\[
(2n),\quad(2n-2,2),\quad(2n-4,2,2),\quad(n,n)
\]

give four independent states in \(V_{2n}\), including at \(n=3\). Therefore

\[
\dim E-D\ge\frac{D^2-3D}{2}+4\ge3
\]

for every nonnegative integer \(D\). This uses the positive \(c>1\) vacuum Virasoro representation, not a positive form on the full seed VOA.

Every odd degree-zero linear operation on \(R_{2n}\), whether a single zero mode or a more complicated returned word, is off-diagonal with respect to (9). Rank-nullity gives

\[
\boxed{\dim\ker Q\ge\dim E-D\ge3.}
\tag{12}
\]

In particular no invertible odd zero mode and no nondegenerate Clifford generator can act on the full critical Ramond space. This statement does not exclude even operations on \(M\), but they need additional OPE information.

Even if an additional odd degree-zero operator \(d\) satisfies \(d^2=0\), its finite-dimensional critical cohomology has Euler superdimension \((A_2-3D)/2\), by (10). Odd cancellation removes equal numbers from \(E\) and \(M\). It therefore cannot leave just the original odd space \(M\) while discarding all of \(E\). A quotient or a new complex that claims to retain \(D\) needs an additional comparison and cannot use Ramond cancellation alone.

## An unavoidable pole

For odd \(n\ge3\), the magnetic module has no conformal weight two, since its smallest possible seed degree is odd and its weight is at least \((3n+1)/2>2\). The electric weight-two piece is

\[
e_2\cong V_2\oplus\Lambda^2 V_1,
\qquad
\dim e_2=a_2+\binom{a_1}{2}>0.
\tag{13}
\]

The strict inequality follows from the nonzero seed conformal vector. Equation (8) therefore has the nonzero coefficient

\[
\boxed{[q^{2-2n}]I_R=a_2+\binom{a_1}{2}>0.}
\tag{14}
\]

It may also have a lower pole from \(e_1\), but no magnetic term cancels (14). Hence this actual Ramond supertrace is not constant. The conclusion uses neither a Hermitian form nor a supersymmetric energy bound.

There is an operator version. Every odd degree-zero map vanishes on \(R_2=e_2\), because its odd target is zero. Thus no such map can satisfy

\[
Q^2=L_0-c_S/24
\]

on \(R\): the right side is the nonzero scalar \(2-2n\) on (13). More generally, a scalar polynomial-square identity \(Q^2=P(L_0)\) would force \(P(h)=0\) at every purely electric weight \(h\). At \(n=1\), the same argument at weight one rules out an \(N=1\) identity whenever \(V_1\ne0\), even though the odd ground state then has weight \(3/2\).

## Actual zero-mode square

Normalize the nonzero odd ground state \(b\) so that

\[
b_{3n-1}b=\mathbf1.
\]

On the parity-twisted module \(R\), the mode indices of \(b\) are half-integral. Its degree-zero mode is the actual operator

\[
Q_b=b_{3n/2-1}.
\tag{15}
\]

The twisted super-Jacobi identity gives, without deleting any singular OPE term,

\[
\boxed{2Q_b^2=\sum_{j=0}^{3n-1}
\binom{3n/2-1}{j}\,o(b_jb).}
\tag{16}
\]

Each \(b_jb\) is an actual even state in \(U\) of weight \(3n-j-1\); its displayed mode is exactly its degree-zero mode. This is the higher-spin replacement for a guessed Ramond supercharge identity. The coefficient of the identity in (16) is \(\binom{3n/2-1}{3n-1}\), and the stress and other neutral OPE states must remain.

In the special situation \(n=1\), \(V_1=0\), the only singular even channels with nonzero coupling to the bare twist are the identity and the total conformal vector. A seed primary inserted alone has zero one-point function on the covering sphere, so additional seed weight-two primaries do not enter this OPE. The Ward coefficient is \(2h_b/c_S=1/16\), so (16) reduces to

\[
Q_b^2=\frac{L_0-2}{32}.
\tag{17}
\]

This checks both the normalization and the vacuum subtraction in (16). It does not generalize to arbitrary seed or higher \(n\).

## A compulsory neutral primary

There is an explicit extra singular channel for every odd \(n\ge3\), already inside the two stress algebras. Write \(L^{(1)},L^{(2)}\) for the seed Virasoro actions, each of central charge \(c=24n\), and put

\[
\begin{aligned}
X&=\omega\otimes\omega,\\
Y&=\left((L_{-2}^{(1)})^2+(L_{-2}^{(2)})^2
-\frac35(L_{-4}^{(1)}+L_{-4}^{(2)})\right)\mathbf1,\\
P&=X-\frac{5c}{2(5c+22)}Y.
\end{aligned}
\tag{18}
\]

The state \(P\in U_4\) is primary for the diagonal Virasoro algebra. Direct commutation gives

\[
L_1X=L_1Y=0,\qquad
L_2X=\frac c2\omega_W,\qquad
L_2Y=\frac{5c+22}{5}\omega_W,
\]

and \(L_rP=0\) for \(r\ge3\). Its original norm is

\[
B_W(P,P)=\frac{c^2(5c+11)}{2(5c+22)}\ne0.
\tag{19}
\]

Let \(\rho_b(A)=\langle b(\infty)A(1)b(0)\rangle\), with the identity OPE coefficient normalized to one as above. The two-branched-point covering map is \(z=t^2\). On each sheet,

\[
T_i(z)=\left(\frac{dt_i}{dz}\right)^2T(t_i)
+\frac c{12}\{t_i,z\},
\qquad t_1=\sqrt z,\quad t_2=-\sqrt z,
\qquad\{\sqrt z,z\}=\frac3{8z^2}.
\tag{20}
\]

At \(z=1\), the product of the two Schwarzian terms contributes \(c^2/1024\), while the seed stress two-point function between \(t=1,-1\) contributes \(c/512\). Hence

\[
\rho_b(X)=\frac{c(c+2)}{1024}.
\tag{21}
\]

For completeness the same-sheet regularization is explicit. With \(z=1+x\), the covered two-point function is

\[
\frac{c}{2}\frac{1}{4z}\frac14
\frac1{(\sqrt z-1)^4}+\frac{c^2}{1024z^2}
=\frac{c}{2x^4}+\frac{c}{16x^2}-\frac{c}{16x}
+\frac{c(c+62)}{1024}+O(x).
\tag{22}
\]

Subtracting the singular OPE terms and the \(3\partial^2T/10\) correction in each summand of \(Y\) gives

\[
\rho_b(Y)=\frac{c(5c+22)}{2560},\qquad
\boxed{\rho_b(P)=\frac c{512}\ne0.}
\tag{23}
\]

The calculation uses only the stress transformation in the BDM covering construction and its original two-point function. The rational expansions in (22)–(23) were also evaluated symbolically with SymPy through `uv run`; no character family was scanned.

Equations (19) and (23) identify the actual projection of the singular OPE coefficient:

\[
\boxed{
\operatorname{proj}_{\mathbb CP}(b_{3n-5}b)
=\frac{5c+22}{256c(5c+11)}P\ne0.
}
\tag{24}
\]

The index \(3n-5\) is nonnegative for odd \(n\ge3\), so this is genuinely a singular channel. Thus the bare fermion OPE does not close on the diagonal Virasoro vacuum module, even when no seed primary is used. An attempted higher superconformal operation must account for this neutral field and the remaining terms in (16).

For a seed Virasoro primary of weight \(h\), the same two-point Ward calculation gives the diagonal matrix coefficient of \(o(P)\) on its twisted image:

\[
\rho_h(P)=
\frac{5c^2-112ch+22c+704h^2-352h}{512(5c+22)}.
\tag{25}
\]

At the selected primary weight \(h=n\), \(c=24n\), this becomes

\[
\rho_n(P)=\frac{n(56n+11)}{64(60n+11)}\ne0.
\tag{26}
\]

Equation (26) is an action calculation on a seed primary when such a primary occurs. It does not claim that all of \(V_n\) is primary or that the complete sum (16) reduces to this single term. In particular no cancellation among other neutral fields has been omitted.

## Genus-one spin covariance

The supertrace (8) has a useful exact interpretation. The other bosonic neighbor of \(S\), namely the transposition orbifold, has character

\[
Z_{\mathrm{orb}}=\frac12\left(f(\tau)^2+f(2\tau)
+f(\tau/2)+f((\tau+1)/2)\right).
\]

Therefore

\[
\boxed{I_R=Z_{V\otimes V}-Z_{\mathrm{orb}}.}
\tag{27}
\]

The sum of the three rescaled copies of \(f\) is its weight-zero degree-two Hecke sum, so (8) is an ordinary modular function. This agrees with invariance of the odd spin structure. Its modularity does not remove the pole (14).

At the level of character data, spin covariance adds no parity obstruction. For any modular \(f\) with nonnegative integral coefficients, the first two projections in (6) are the graded symmetric and exterior squares, and the latter two are the exact parity projections of seed degrees. Thus their coefficients are integral and nonnegative. The formal violating seed \(j^n+1\), with the positive Virasoro multiplicities established in the supplied [formal obstruction](../../lin-pei-divisibility/work/modular-route.md#all-order-formal-obstruction), consequently passes these four spin-sector character tests. Its constant coefficient is \(1\pmod{24}\), including odd \(n\). This observation constructs no VOA or spin sewing theory; it isolates the limitation of genus-one data.

## Bare fermion crossing

The first scalar spin sewing test has the same limitation. Use \(x=\lambda(\tau)\) and normalize the four-bare-twist correlator as in the supplied [permutation operation calculation](permutation-operation.md#exact-four-point-transform):

\[
\mathscr G_f(x)=\frac{f(\tau(x))}{[256x(1-x)]^n}.
\tag{28}
\]

The two branch-point blocks and their ordinary Virasoro decomposition are constructed there from original covering two-point Gram contractions, with the normalization from [Ares–Santachiara–Viti, arXiv:2107.13925, equations (3.18), (3.19), (3.22)](https://arxiv.org/pdf/2107.13925). For odd \(n\), the missing crossing sign has an actual interpretation: \(b\) is fermionic. Directly from the anharmonic invariance of \(f\),

\[
\mathscr G_f(1-x)=\mathscr G_f(x),\qquad
\boxed{\mathscr G_f(1/x)=-x^{3n}\mathscr G_f(x).}
\tag{29}
\]

These are the super crossing identities for four identical odd fields of weight \(3n/2\), in the ordered insertion convention \((\infty,1,x,0)\). For example the basic fermion at weight \(1/2\) has \((1-x+x^2)/(x(1-x))\), which has the same minus sign under \(x\mapsto1/x\).

The local block positivity argument does not use the parity of the external field. Its coefficient is the square of a real covering functional contracted with the positive Gram matrix of an auxiliary \(c>1\) seed Virasoro representation. Fermionic exchange changes (29), but does not change that contraction. Both the bosonic even-\(n\) case and the fermionic odd-\(n\) case allow precisely even-weight primary channels: super skew symmetry contributes the fermion sign while \(2h_b=3n\) changes parity at the same time.

Hence the formal \(f=j^n+1\) also passes the bare-fermion four-point crossing and nonnegative ordinary Virasoro-block test for odd \(n\). This extends the existing bosonic even-\(n\) test to the natural spin statistics, not to arbitrary spin sewing amplitudes or to OPEs with general seed states. Those amplitudes can contain additional realization information.

## Original form and duality

The companion [Ramond indicator calculation](permutation-spin-indicator.md) retains the original pairings. It identifies the magnetic form on \(m_{2n}=V_n\) with the normalized symmetric invariant form of \(V\), using the coordinate change in the permutation-twisted construction. All four simple currents in (2) have second Frobenius–Schur indicator \(+1\), including \(m\) and the fermion \(\epsilon\).

In particular fermionic statistics does not turn the magnetic coefficient space into an alternating space. Because \(e\) and \(m\) are inequivalent self-dual \(U\)-modules, the Ramond pairing is block diagonal on these summands, and there is no odd \(U\)-linear self-duality. Relative scalars needed by a full twisted supermodule pairing do not change the symmetry of either restricted form.

The construction has therefore located the original \(D\) exactly, but has not obtained \(2\mid D\), \(4\mid D\), or the full \(12\mid nD\). A viable continuation needs an additional actual operation on the magnetic summand, or a sewing invariant with a proved comparison that retains \(D\) despite the electric contribution in (9).
