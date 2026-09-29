# Even form in the higher-content minus branch

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown skill is applied. This note refines the [order-eight fixed-lattice calculation](order-eight-fixed-lattice.md) when the minus-one lattice has content four or eight. It records structural and defect bounds, including the exact shift kernel. It does not infer a new orbifold divisibility statement from these bounds alone.

## Setup and result

Let \(L\) be positive definite even unimodular of rank \(24n\), and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad h\in K_{\mathbb Q},\qquad K=L^\nu
\]

have actual order eight and type zero, with \(\nu\) of order eight. Write its eigenvalue multiplicities as \((r,t,s,s,u,u,u,u)\), with the last four belonging to the primitive eighth roots. Assume \(r>0\), \(\operatorname{content}(K)=8\), and \(\operatorname{content}(N)\in\{4,8\}\), where

\[
N=L\cap\ker(\nu+1),\quad F=L^{\nu^2},\quad Q=L^{\nu^4},
\quad S=L\cap\ker(\nu^2+1),\quad T=L\cap Q_{\mathbb Q}^{\perp}.
\]

Content always means bilinear pairing content. Use the original form \(B\). The fixed-lattice calculation has \(b=c=0\), and supplies

\[
K=(P,8C_P),\qquad F=(P_F,4C_F),
\qquad P,P_F\text{ integral unimodular},
\]

\[
A_N\cong(\mathbb Z/8)^r\oplus(\mathbb Z/4)^a,\qquad
t=r+a,\qquad R:=\operatorname{rk}F=2r+a.
\tag{1}
\]

Thus \(a=0\) is exactly the content-eight case; \(a>0\) is exactly the content-four case. The principal new assertion is

\[
\boxed{C_F(f,\nu f)\in2\mathbb Z\quad(f\in F),\qquad 8\mid a.}
\tag{2}
\]

The projection \(\pi_FQ=F/2\) holds for every quarter-sector defect \(D_4\). At odd \(n\), the primitive square-sector defect \(D_2\) is at least sixteen. In the content-four case there are stronger bounds, valid for every \(n\):

\[
\boxed{D_2\ge2^a\ge256,\qquad
D_4\ge2^{a/2}\ge16,\qquad
D\ge2^{3a/2}\ge4096,}
\tag{3}
\]

where \(D\) is the common odd-sector defect. The content-eight case admits \(D_4=1\) at odd \(n\); an actual example appears below.

## Even unimodular form

The lattice \(F\) is primitive in \(Q\). Restriction of integer-valued homomorphisms to a primitive sublattice is surjective, so

\[
\pi_FQ^*=F^*=F/4.
\]

For \(f\in F\), choose \(q^*\in Q^*\) with exact \(F\)-component \(f/4\), and write \(q^*=f/4+y\) with \(y\in S_{\mathbb Q}\). Since \(\nu^2=-1\) on \(S_{\mathbb Q}\), orthogonality gives \(B(y,\nu y)=0\). Consequently

\[
B(q^*,\nu q^*)=\frac{C_F(f,\nu f)}4.
\]

The discriminant of the involution-fixed lattice \(Q\) is elementary two-primary, hence \(2Q^*\subset Q\). Since \(\nu q^*\in Q^*\), this proves

\[
\frac{C_F(f,\nu f)}2=B(2q^*,\nu q^*)\in\mathbb Z.
\]

The symmetric form \(C_F(x,\nu y)\) is integral unimodular and even. Its signature is \((r,t)\): \(\nu\) acts as \(+1\) on \(K_{\mathbb R}\) and \(-1\) on \(N_{\mathbb R}\). The signature of an even unimodular lattice is divisible by eight, so \(r-t=-a\) is divisible by eight. This proves (2) without using the shift or the type-zero condition.

## Projection and exact phase

In the second glue \(Q\supset F\perp S\), the projected group satisfies

\[
2A_F\subset H_F\subset A_F[2].
\]

Here \(A_F=(\mathbb Z/4)^R\), so both outer groups coincide. Their inverse image in \(F^*\) is \(F/2\). Therefore

\[
\boxed{\pi_FQ=F/2}
\tag{4}
\]

holds for every \(D_4\), rather than only at defect one.

Choose the characteristic vector \(w\in P\) representing the actual shift exactly as \(h=w/16\). The [reviewed power-phase calculation](order-eight-fixed-lattice.md#exact-square-and-fourth-power-phase) gives

\[
\psi_2(f)=e^{2\pi iB(w/8,f)},\qquad
\psi_4(q)=e^{2\pi iB(w/4,q)}.
\tag{5}
\]

These include the cancellation of a possibly order-sixteen standard lift. For \(f\in F\), let \(k=(1+\nu)f\in K\). Directly,

\[
C_P(k,k)=C_F(f,f)+C_F(f,\nu f).
\]

The second summand is even by (2). Comparing the two expressions for \(\psi_2(f)=(-1)^{C_P(k,k)}\) yields

\[
\boxed{C_F(w,f)\equiv C_F(f,f)\pmod2.}
\tag{6}
\]

Thus the same \(w\), viewed in \(F\), is characteristic for \(P_F\). The first glue gives \((1+\nu)F=K\); hence \(\psi_2\) is trivial exactly when \(P\) is even. Equation (6) also says that this happens exactly when \(P_F\) is even.

For every \(v\in N\), equation (4) supplies \(q_v\in Q\) with exact projection \(v/2\). Its \(K\)-component is zero, so \(\psi_4(q_v)=1\). Put \(Q_0=\ker\psi_4\) and \(z=w/4\). Then

\[
N\cap2\pi_N(Q_0)=N,
\]

\[
\boxed{
B(v,p)=2B(q_v,p+z)\in2\mathbb Z
\quad\bigl(v\in N,\ p\in(Q^*-z)\cap F_{\mathbb R}\bigr).
}
\tag{7}
\]

Indeed the \(S\)-component of \(q_v\) is perpendicular to \(p\), and \(B(q_v,z)=0\). This is the same exact even-charge conclusion as in the earlier defect-one argument, now without a defect hypothesis. It does not itself supply the stronger selected current-trace divisibility needed when \(N\) has content four or eight.

## Surviving square kernel

Let \(F_0=\ker\psi_2\subset F\). If \(P_F\) is even, then \(F_0=F\), with content four. If \(P_F\) is odd, (6) identifies \(F_0\) with its even sublattice, with the form multiplied by four.

For completeness, the even sublattice of an odd unimodular lattice of rank \(R>2\) has pairing content one. Modulo two it is the hyperplane \(E=w^\perp\) in a nondegenerate bilinear space of dimension \(R\). If every pairing on \(E\) vanished, then \(E\subset E^\perp\), whereas \(\dim E=R-1>1=\dim E^\perp\). Thus it contains an odd pairing. The pairing content of this index-two sublattice can have no odd prime divisor, because its determinant is four. It is consequently one.

Here \(R=2r+a\ge2\), so there is only one possible exceptional rank. If \(R=2\), then \(r=1,a=0\), and the positive definite integral unimodular lattice \(P_F\) is \(\mathbb Z^2\). One quick proof uses a reduced binary Gram matrix: determinant one and \(|b|\le a/2\le c/2\) imply \(1=ac-b^2\ge3a^2/4\), hence \(a=1\), after which the lattice splits as \(\mathbb Z^2\). Its even sublattice is \(D_2\), with pairing content two. Therefore

\[
\boxed{
\operatorname{content}(F_0)=
\begin{cases}
8,&R=2,\\
4,&R>2.
\end{cases}}
\tag{8}
\]

The first line is a conditional statement about any actual rank-two instance; no such full lattice is constructed here. Locally, \(\nu\) is conjugate to coordinate interchange up to signs, and \(K=N=\langle8\rangle\). The rank and type equations permit the tuple \(n=3\), \((r,t,s,u)=(1,1,21,7)\), but feasibility of these numerical equations is not an existence proof.

## Module bound and defect

The second discriminant calculation, specialized to \(b=c=0\), reads

\[
A_S\cong(\mathbb Z/4)^{2r+a}\oplus(\mathbb Z/2)^e,
\qquad \ell(A_Q)=4r+2a+e.
\tag{9}
\]

On \(A_Q\), the operator \(\nu-1\) has exactly \(r\) Jordan blocks of size four and \(a\) of size three. The remaining blocks have size one or two and total dimension \(e-a\). In particular \(e\ge a\).

There are two useful bounds on \(e\):

\[
\boxed{e+a\le2(s-r),\qquad e+a\le2(u-r).}
\tag{10}
\]

For the first, use \(\mathcal O=\mathbb Z_2[i]\), with uniformizer \(\pi=1-i\). The module \(S\otimes\mathbb Z_2\) and its dual are free of rank \(s\) over this discrete valuation ring. Its discriminant is killed by \(\pi^4\). The mandatory equivariant graph identifies \(2A_S\) with \(2A_F\), on which \(\nu-1\) has \(r\) size-two blocks and \(a\) size-one blocks. Hence the elementary divisor decomposition has the form

\[
A_S\cong
(\mathcal O/\pi^4)^r\oplus(\mathcal O/\pi^3)^a
\oplus(\mathcal O/\pi^2)^j\oplus(\mathcal O/\pi)^k,
\]

\[
e=a+2j+k,\qquad r+a+j+k\le s.
\]

These equations give the first inequality in (10), and also \(s\ge r+a\).

For the second, the ring \(\mathcal R=\mathbb Z_2[\zeta_8]\) is a discrete valuation ring, since \((1+x)^4+1\) is Eisenstein at two. The module \(T\otimes\mathbb Z_2\) is free of rank \(u\). Thus \(T/2T\) has exactly \(u\) Jordan blocks of size four for \(\nu-1\). There is an equivariant injection

\[
A_T\longrightarrow T/2T,\qquad x+T\longmapsto2x+2T,
\]

because \(2T^*\subset T\). Unimodular glue identifies \(A_T\) equivariantly with \(A_Q\). A submodule of \(u\) cyclic \(\mathcal R/2\)-modules has at most \(u\) cyclic summands. Its \(r\) size-four blocks, \(a\) size-three blocks, and remaining dimension \(e-a\) require at least \(r+a+(e-a)/2\) summands. This proves the second inequality in (10), and \(u\ge r+a\).

The exact defect formulas are

\[
\log_2D_2=s+u-2r-a,\qquad
\log_2D_4=2u-2r-a-e/2,
\]

\[
\log_2D=\frac{a+(s-r)+(u-r)}2.
\tag{11}
\]

They are integers for actual lattices; in particular \(e\) is even. Equations (9)–(10) give

\[
\boxed{\log_2D_2\ge e\ge a,\qquad
\log_2D_4\ge e/2\ge a/2,\qquad
\log_2D\ge a+e/2\ge3a/2.}
\tag{12}
\]

For \(a>0\), (2) now proves (3). The rank bound

\[
24n=2r+a+2s+4u\ge8r+7a
\]

is another immediate consequence.

## Actual type arithmetic

The actual type-zero congruence, retaining the characteristic shift, is

\[
r+4t+6s+11u\equiv0\pmod8.
\]

Write \(a=8A\), \(s=r+a+x\), and \(u=r+a+y\), where \(A,x,y\ge0\) by the preceding section. Combining the rank equation with this congruence gives

\[
4r+28A+x+2y=12n,\qquad 2r+y\equiv0\pmod8.
\]

Thus, for the positive integer \(k=(2r+y)/8\),

\[
\boxed{x=12n-28A-16k\ge0,\qquad
\log_2D_2=8A+x+y.}
\tag{13}
\]

In particular this entire higher-content minus branch is absent at \(n=1\). If \(n\) is odd and \(A=0\), then \(x\equiv12n\pmod{16}\), so \(x\ge4\). If \(A>0\), equation (12) already gives \(\log_2D_2\ge8\). Therefore

\[
\boxed{n\text{ odd}\quad\Longrightarrow\quad D_2\ge16.}
\tag{14}
\]

This also follows from the [full-content-four characteristic theorem](lattice-order-four-shift.md), applied to the actual order-four automorphism \(g^2\), whose full fixed lattice is \(F\). Equality in (14) requires \(a=0\), \(x=4\), and \(y=0\). Consequently \(n\equiv3\pmod4\) and

\[
(r,t,s,u)=(3n-1,3n-1,3n+3,3n-1).
\]

These are necessary conditions for equality, not an existence assertion for every such \(n\).

## Defect-one example

In the content-eight case, \(a=0\). Put \(\beta=s-r\) and \(\gamma=u-r\). The rank equation makes \(\beta\) even, and integrality of \(D=2^{(\beta+\gamma)/2}\) then makes \(\gamma\) even. Equation (10) gives \(e\le2\gamma\), so

\[
\log_2D_4=2\gamma-e/2\ge\gamma.
\]

The exponent cannot equal one: that would force \(\gamma=0\), then \(e=0\), making the exponent zero. Therefore

\[
\boxed{a=0\quad\Longrightarrow\quad D_4=1\text{ or }D_4\ge4.}
\]

Also \(D_2=D^2\). The [reviewed odd-sector bound](lattice-order-eight-defect.md#small-multiplicity) consequently gives \(D_2\ge16\) whenever \(4\nmid n\), extending (14) within this subbranch.

If \(D_4=1\), either the preceding inequality or the [reviewed defect-one collapse](order-eight-fixed-lattice.md#defect-one-boundary) gives \(e=0\), \(u=r\). Rank and actual type then give

\[
4\mid r,\qquad s=12n-3r,\qquad
D_2=2^{12n-4r}.
\]

Odd \(n\) is possible. Take the actual [sharp example](lattice-order-eight-defect.md#actual-sharp-example)

\[
L=E_8^9,
\]

with an ordinary eight-cycle on the first eight factors and a coordinate fourvolution \(J\), \(J^2=-1\), on the last factor. Its product lift has actual order eight and twisted weight three, hence type zero. Here

\[
n=3,\qquad(r,t,s,u)=(8,8,12,8),
\qquad K=N=\sqrt8E_8,
\]

\[
F=2E_8^2,\qquad
Q=(\sqrt2E_8)^4\perp E_8,
\]

\[
D=4,\qquad D_2=16,\qquad D_4=1.
\tag{15}
\]

Indeed \(\det Q=2^{32}\) and its moving rank is 32. This realizes the lower bound (14) and disproves any blanket assertion that \(D_4\) is even in the content-eight case at odd \(n\). It does not assert failure of orbifold divisibility.

## Review

The order_eight_square_glue agent independently checked the even-form proof, the projection and phases, the two module bounds, and the type arithmetic. The fresh even_fixed_form_review agent passed the complete updated note, including the rank-two kernel exception, all-\(D_4\) projection, content-eight exclusion of \(D_4=2\), and actual example, and reopened Gemünden–Keller for the power signs. Its separate reviewer independently passed the module and arithmetic sections. The square_projection agent also passed an independent readback of the even-form, module-bound, and type sections. **Final review: PASS.**
