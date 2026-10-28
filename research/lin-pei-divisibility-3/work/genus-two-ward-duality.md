# The selected coefficient adjoint of the logarithmic Ward operator

Eighth-batch research, 2026-10-28. This note uses the actual Ward operator and finite differential carrier of [cofinite-logarithmic-operator.md](cofinite-logarithmic-operator.md), together with the coefficient pairing of [selected-extension-duality.md](selected-extension-duality.md). Its scope is the one-character-factor pairing \([q^n](Pfg)\). No identification with a physical two-torus pairing is asserted. The new calculations below are author derivations awaiting independent review.

## The coefficient integration by parts

Let

\[
A_n=R[q]/(q^{n+1}),\qquad
P(q)=\sum_{m\ge0}d_mq^m,\quad d_0=1,\quad d_n=D,
\qquad h=\frac{\Theta P}{P},\quad \Theta=q\partial_q.
\]

The actual selected coefficient pairing is the perfect symmetric form

\[
B_\Lambda(f,g)=[q^n](Pfg).
\tag{1}
\]

Since coefficient extraction gives \([q^n]\Theta(Pfg)=n[q^n](Pfg)\), one has the exact integral identity

\[
\boxed{
B_\Lambda(\Theta f,g)+B_\Lambda(f,\Theta g)
=B_\Lambda((n-h)f,g).
}
\tag{2}
\]

All multiplication operators are self-adjoint, and therefore

\[
\boxed{\Theta^\dagger=n-\Theta-h.}
\tag{3}
\]

The raw source operator obeys \(\mathsf Z\nabla_{\mathrm{raw}}=\Theta\mathsf Z\). In the normalized coefficient coordinate \(\pi=\mathsf Z/P\), its target action is

\[
L=P^{-1}\Theta P=\Theta+h,
\qquad \pi\nabla_{\mathrm{raw}}=L\pi.
\tag{4}
\]

Consequently its actual adjoint for (1) is

\[
\boxed{L^\dagger=n-\Theta,\qquad L+L^\dagger=n+h.}
\tag{5}
\]

The distinction between (3) and (5) is the scalar gauge; omitting \(h\) from the raw action changes the source phase. The character phase \(L-n\) has adjoint \(-\Theta\).

## The induced Ore adjoint

Write \(\mathscr D_A=A[\delta;\Theta]\), where \(A=R[[q]]\). In normalized coefficients let \(\delta\) act by \(L\). Formula (5) is represented by the integral anti-involution

\[
\boxed{
a^*=a\quad(a\in A),\qquad
\delta^*=n-\delta+h=P(n-\delta)P^{-1}.
}
\tag{6}
\]

Reversing the Ore relation verifies that (6) is an anti-homomorphism, and applying it twice fixes \(\delta\). Unit conjugation preserves every two-sided ideal. Thus adjoint compatibility of the polynomial carrier

\[
\mathscr D_{12}=
\mathscr D_A/\langle12,G(\delta)\rangle,
\qquad G(t)=t(t-1)(t-2)(t-3),
\tag{7}
\]

reduces to compatibility with \(\delta\mapsto n-\delta\).

At a prime over two, \(12R=4R\). The exact finite-difference identity

\[
G(t+1)-G(t)=4t(t-1)(t-2)
\]

and the reflection identity \(G(3-t)=G(t)\) show that \(G(n-t)\equiv G(t)\pmod4\). Hence the two-sided ideal in (7) is preserved by (6).

At a prime over three, \(12R=3R\), and

\[
\overline G(t)=t\psi(t),\qquad \psi(t)=t^3-t,
\qquad
\boxed{\overline G(n-t)-\overline G(t)=-n\psi(t).}
\tag{8}
\]

If \(3\nmid n\), the ideal in (7) is not preserved. This failure is already detected after setting \(q=0\), where the quotient is \((R/3R)[t]/(\overline G)\), \(h(0)=0\), and the nonzero polynomial \(\psi\) has degree three. Thus the actual coefficient adjoint takes the universal four-generator carrier to a different polynomial quotient.

The smallest two-sided quotient imposing both polynomial rows has, at three with \(n\) a unit, the additional relation

\[
\boxed{\psi(\delta)=\delta^3-\delta=0.}
\tag{9}
\]

Conversely (9) implies both rows, since \(G=\delta\psi\) and \(G(n-\delta)=(\delta-n)\psi\). The element \(\psi\) is central modulo three, because \(\Theta^3=\Theta\) on \((R/3R)[[q]]\). It also annihilates the actual scalar trace target. Equation (9) is therefore a valid extra evaluation relation; it is not automatically an original Ward boundary.

There is a positive alternative which retains a map to the old carrier instead of imposing this additional row. Define

\[
H_n(t)=G(t)G(n-t),\qquad
\mathscr D_{12}^{\mathrm{ref}}
=\mathscr D_A/\langle12,H_n(\delta)\rangle.
\tag{9a}
\]

This monic degree-eight polynomial satisfies \(H_n(n-t)=H_n(t)\), so the anti-involution (6) preserves its two-sided ideal. It annihilates the actual scalar target modulo twelve and is a multiple of \(G\). Therefore the actual source gives a derived comparison

\[
\mathscr D_{12}^{\mathrm{ref}}
\otimes_{\mathscr D_A}^{\mathbf L}\mathsf C_A(S)
\longrightarrow
\mathscr D_{12}\otimes_{\mathscr D_A}^{\mathbf L}\mathsf C_A(S).
\tag{9b}
\]

If \(b_1,\ldots,b_s\) are the existing differential generators of weight at most \(B_0\), the zeroth homology on the left is generated over \(A/12A\) by \(\delta^i b_j\), \(0\le i\le7\), and hence has at most \(8s\) generators of state weight at most \(B_0+14\). This is an actual finite derived carrier with an adjoint-stable coefficient algebra. It supplies neither a self-duality of the current complex nor a comparison with the physical Gram pairing.

At three with \(n\) a unit, the smaller polynomial \(t(t-n)(t^3-t)\) has degree five, is a multiple of both reflected rows, and changes sign under \(t\mapsto n-t\). It gives the analogous refinement with at most \(5s\) generators and weight bound \(B_0+8\).

## The selected Ward orbit is smaller than the universal defect

There is a useful positive refinement. The selected column in the actual carrier is

\[
\omega=\delta\mathbf1.
\]

Modulo three, the already imposed row \(G(\delta)\mathbf1=0\) gives

\[
\boxed{\psi(\delta)\omega=0.}
\tag{10}
\]

Centrality then makes \(\psi\) vanish on the whole differential submodule generated by \(\omega\). Thus the extra adjoint-closure row is unnecessary on this particular Ward orbit. This does not show that quotienting the ambient source by \(\psi\) injects that submodule: new ambient relations can intersect it. It also does not identify the entire selected current image with the differential span of \(\omega\), because the bounded module \(E_e\) retains all original VOA modes.

The intersection issue is explicit already at \(q=0\). Over a field \(k\) of characteristic three, put \(M=k[t]/(t\psi)\). Then \(tM\simeq k[t]/(\psi)\), while the nonzero submodule \(\psi M\) lies inside \(tM\), since \(\psi=t(t^2-1)\). Passing from \(M\) to \(M/\psi M\) deletes the eigenvalue-zero component of this selected orbit, despite \(\psi(tM)=0\). This is the actual polynomial-carrier resonance, rather than an arbitrary rank-one comparison module.

The next question is whether an actual duality-compatible operation on this retained orbit gives a new selected relation, rather than merely the known coefficient \([q^n]\Theta P=nD\). The coefficient contact and the distinction between the external scalar \(u\) and the vacuum must be retained in that comparison.

## The canonical coefficient cap and its Ward contact

Let \(\Lambda(f)=[q^n](Pf)\). Its adjoint for (1), with the standard pairing on the external scalar line, is \(\Lambda^\dagger(1)=1\). The resulting integral coefficient endomorphism is

\[
T=\Lambda^\dagger\Lambda=1\cdot\Lambda,
\qquad T(f)=\Lambda(f)1.
\tag{11}
\]

This map is self-adjoint and has rank one, but it is not a normalized projector:

\[
\boxed{T^2=DT,\qquad \operatorname{Tr}T=D,\qquad T(1)=D1.}
\tag{12}
\]

These identities preserve the distinction between the coefficient-pushout basis \(u\) and the actual vacuum. The vacuum is sent to \(Du\) by \(\Lambda\), exactly as in the selected extension.

The raw Ward action satisfies an exact left-eigenfunctional identity,

\[
\Lambda L(f)=[q^n]\Theta(Pf)=n\Lambda(f).
\]

Hence

\[
TL=nT,\qquad LT=h\Lambda,\qquad
\boxed{[L,T]=(h-n)\Lambda.}
\tag{13}
\]

The contact in (13) is square-zero, since \(\Lambda(h-n)=0\). Its zero trace is the integration-by-parts identity \(\Lambda(h)=nD\); it does not make the individual term \(nD\) vanish.

The selected square scalar has a precise expression using these actual coefficient operations:

\[
\boxed{
\operatorname{Tr}(TLT)=nD^2,
\qquad
\mathcal T_2=\frac1{12}\operatorname{Tr}(TLT).
}
\tag{14}
\]

The first trace is an ordinary integral trace. Divisibility by twelve is still an additional assertion. More generally,

\[
\boxed{
TL^aT=n^aD\,T,\qquad
\operatorname{Tr}(TL^aT)=n^aD^2
\quad(a\ge0).
}
\tag{15}
\]

Thus compressing the evaluation relation \(G(L)=0\pmod{12}\) with this cap gives precisely \(G(n)D^2=0\pmod{12}\). The factor \(G(n)\) is already divisible by twenty-four for every integer \(n\); this relation does not isolate the first moment in (14). At three the extra adjoint-closure row \(\psi(L)=0\) similarly yields \((n^3-n)D^2=0\), which is automatic modulo three.

There is an operator-source distinction as well. Every element of the actual scalar logarithmic Ore image preserves the \(q\)-adic filtration: both multiplication by \(A_n\) and \(L=\Theta+h\) preserve it. In contrast,

\[
T(q^n)=1
\]

because \(P(0)=1\). Therefore \(T\) is not supplied by that Ore image for \(n\ge1\). It is an integral coefficient map furnished by the Frobenius duality, whose realization as a physical cap compatible with all current relations is additional structure. Formula (14) does not supply such a realization by itself.

## The pairing center and the two elliptic marks

The one-factor pairing (1) is tied to a single coefficient of degree \(n\). It must not be used to identify two independent critical coefficients with one self-pairing. If two degree-\(n\) terms are combined into one product variable, their degree is \(2n\), and the raw top-coefficient pairing has adjoint \(2n-\Theta\). It allows a pairing between the two eigenvalue-\(n\) terms. Replacing that center by \(n\) would change the coefficient operation.

The actual geometric source in [genus-two-separating-source.md](genus-two-separating-source.md#the-elliptic-trace-marks-have-different-degrees) also retains a degree-zero constant dual mark and a degree-one residue dual mark. Equations (2)–(15) do not identify those two cohomological classes, and the square-zero contact (13) is not a null-homotopy of their physical linking value. A positive selected result must compare the coefficient cap (11) with those two marks and the original mixed coevaluation, including the raw Ward contact.
