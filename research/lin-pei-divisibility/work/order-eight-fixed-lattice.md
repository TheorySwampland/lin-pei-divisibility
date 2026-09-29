# Fixed lattice in the order-eight branch

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown skill is applied. This note gives structural input for the genuine order-eight branch of the [canonical tower](lattice-order-eight.md). Its projection and phase calculation supplies the structural input for the [content-two minus-lattice theorem](order-eight-even-minus.md).

## Setup and result

Let \(L\) be positive definite even unimodular of rank \(24n\), and let \(\nu\) have order eight. Put

\[
K=L^\nu,\qquad N=L\cap\ker(\nu+1),\qquad
F=L^{\nu^2},\qquad Q=L^{\nu^4},
\]

\[
S=L\cap\ker(\nu^2+1),\qquad
T=L\cap Q_{\mathbb Q}^{\perp}.
\]

Write the eigenvalue multiplicities as \((r,t,s,s,u,u,u,u)\), so \(\operatorname{rk}S=2s\), \(\operatorname{rk}T=4u\), and

\[
r+t+2s+4u=24n.
\]

Assume \(r>0\), \(\operatorname{content}(K)=8\), and every pairing on \(N\) is even. Thus

\[
K=(P,8C),\qquad P\text{ integral unimodular},\qquad A_K\cong(\mathbb Z/8)^r.
\]

Here \(A_X=X^*/X\), and content always means bilinear pairing content. There are nonnegative integers \(a,b\) with

\[
\boxed{
A_N\cong(\mathbb Z/8)^r\oplus(\mathbb Z/4)^a\oplus(\mathbb Z/2)^b,
\qquad t=r+a+b,
}
\tag{1}
\]

\[
\boxed{
A_F\cong(\mathbb Z/4)^{2r+a}\oplus(\mathbb Z/2)^b,
\qquad B(F,F)\subset2\mathbb Z.
}
\tag{2}
\]

Consequently \(F=\sqrt2J_F\) for an integral lattice with

\[
\det J_F=2^{2r+a}>1.
\tag{3}
\]

In particular the hypotheses do **not** make \(J_F\) unimodular. If \(b>0\), both \(N\) and \(F\) have content two. If \(b=0\), \(F=2P_F\) for an integral unimodular lattice \(P_F\), and its content is four.

For an actual shifted lift \(g=\widehat\nu e^{2\pi i h_0}\) of order eight and type zero, the exact phases of \(g^2\) on \(V_F\) and of \(g^4\) on \(V_Q\) are determined below. The quarter-sector defect

\[
D_4=2^{(4u-\ell(A_Q))/2}
\tag{4}
\]

can equal one even when \(n\) is odd and \(N\) has content two. An actual product example is included.

## First discriminant glue

The primitive eigensublattices \(K,N\subset F\) give graph glue

\[
\Gamma\subset A_K\oplus A_N.
\]

Its two projections are injective. Because \(\nu\) is an involution on \(F\), \(2F\subset K\perp N\), so both projected glue groups have exponent two. In particular \(\Gamma_K\subset A_K[2]=4A_K\).

The fixed lattice of \(\nu^2\) has discriminant exponent dividing four. Suppose \(\Gamma_K\) were a proper subgroup of \(4A_K\). Nondegeneracy of the unimodular form \(C\bmod2\) supplies an order-eight class \(\alpha\in A_K\) orthogonal to \(\Gamma_K\). Then \((\alpha,0)\in\Gamma^\perp\), but \((4\alpha,0)\notin\Gamma\), because the other projection of \(\Gamma\) is injective. Its image in \(A_F=\Gamma^\perp/\Gamma\) would have order eight, a contradiction. Hence

\[
\Gamma_K=4A_K,\qquad |\Gamma|=2^r.
\]

Both projections of \(\Gamma^\perp\) are surjective: a character on either projected glue subgroup extends to its full nondegenerate discriminant group, and the other component can cancel that character. Since \(4\Gamma^\perp\subset\Gamma\), its projection onto \(A_K\) is all of \(4A_K=\Gamma_K\). Injectivity of this projection on \(\Gamma\) therefore gives

\[
4\Gamma^\perp=\Gamma,\qquad
\Gamma_N=4A_N.
\tag{5}
\]

The discriminant exponent of \(N\), the fixed lattice of \(-\nu\), divides eight. All its Gram entries are even, so its Smith factors are two, four or eight. Equation (5) proves (1).

Every glue vector has a representative \(k/2+4y\), with \(k\in K\) and \(y\in N^*\). Pairing it with \(K\) or \(N\) gives a multiple of four. Pairings between two such representatives are even: the \(K\) term is \(B(k,k')/4\in2\mathbb Z\), and the other term is \(16B(y,y')\in2\mathbb Z\) because \(8N^*\subset N\). Thus every pairing on \(F\) is even. Moreover

\[
\det F=\frac{\det K\det N}{|\Gamma|^2}
=2^{4r+2a+b}.
\]

Its rank is \(2r+a+b\), and its discriminant exponent divides four. All Smith factors are therefore two or four; the determinant fixes their multiplicities as in (2). Dividing its Gram form by two proves (3).

## Action on the first discriminant

The following description is local at two. Write

\[
N\cong8U\perp4V\perp2W,
\qquad \operatorname{rk}U=r,\quad\operatorname{rk}V=a,\quad\operatorname{rk}W=b,
\]

with each displayed unscaled form unimodular. Choose bases so that the graph in (5) matches the reductions of \(P\) and \(U\). The condition \(4\Gamma^\perp\subset\Gamma\) forces this matching to preserve their nondegenerate bilinear forms modulo two. In the paired part, use the basis \(k,(k+n)/2\); its Gram matrix is

\[
4\mathcal T,
\qquad
\mathcal T=
\begin{pmatrix}
2P&P\\
P&(P+U)/2
\end{pmatrix}.
\]

The matrix \(\mathcal T\) is integral unimodular. On this basis the involution is

\[
\begin{pmatrix}I&I\\0&-I\end{pmatrix}.
\]

Thus the action on the factors of (2) is, respectively,

\[
\begin{pmatrix}I&I\\0&-I\end{pmatrix}
\text{ on }(\mathbb Z/4)^{2r},
\qquad -I\text{ on }(\mathbb Z/4)^a,
\qquad I\text{ on }(\mathbb Z/2)^b.
\tag{6}
\]

In particular,

\[
\operatorname{rank}_{\mathbb F_2}(\nu-1\mid2A_F)=r.
\tag{7}
\]

No trivial action on the fixed discriminant is assumed.

## Second discriminant glue

Put \(d=2r+a\). The graph glue for \(Q\supset F\perp S\) has exponent two, because \(\nu^2\) is an involution on \(Q\). The discriminant \(A_Q\) is elementary two-primary. If \(H_F\subset A_F[2]\) is the projected glue, the inclusion \(2\Gamma^\perp\subset\Gamma\) forces

\[
2A_F\subset H_F\subset A_F[2].
\]

Indeed an element of \(H_F^\perp\) gives a class \((x,0)\in\Gamma^\perp\), so its double must vanish by graph injectivity. Taking annihilators yields the left inclusion. Projection surjectivity then identifies the mandatory graph \(2A_F\cong2A_S\). Consequently there are integers \(e,c\ge0\) such that

\[
A_S\cong(\mathbb Z/4)^d\oplus(\mathbb Z/2)^e,
\qquad |\Gamma|=2^{d+c},
\qquad 0\le c\le\min(b,e).
\tag{8}
\]

The lattice \(S\) can have additional Smith factors equal to one; hence \(d+e\le2s\), with equality exactly when every pairing on \(S\) is even. The determinant gives

\[
\boxed{\ell(A_Q)=2d+b+e-2c.}
\tag{9}
\]

Here \(\ell(A_Q)\) is its dimension over \(\mathbb F_2\). Its rank is \(d+b+2s\). Therefore

\[
\boxed{
Q=\sqrt2J_Q\text{ with }J_Q\text{ integral unimodular}
\quad\Longleftrightarrow\quad
c=0\text{ and }B(S,S)\subset2\mathbb Z.
}
\tag{10}
\]

In the other cases \(Q\) has content one. To see the equivalence, an elementary discriminant has all Smith factors equal to two exactly when \(\ell(A_Q)=\operatorname{rk}Q\). By (9), equality means \(d+e-2c=2s\); the bound \(d+e\le2s\) forces both stated conditions.

Let \(D=\nu-1\) act on \(A_Q\). Then \(D^4=0\). Since \(\nu^2\) is the identity on \(F\) and minus the identity on \(S\), the image of \(D^2\) consists exactly of the classes \((0,2y)\), \(y\in A_S\). These inject into the quotient by graph injectivity. Equation (7) and equivariance of the mandatory graph give

\[
\boxed{\operatorname{rank}D^2=d,\qquad
\operatorname{rank}D^3=r.}
\tag{11}
\]

It follows that the Jordan form has exactly \(r\) blocks of size four and \(a\) blocks of size three. Blocks of size one or two can remain; their total dimension is \(b+e-2c-a\).

## Exact square and fourth-power phase

Now let \(g=\widehat\nu e^{2\pi i h_0}\) have actual order eight and type zero, with \(h\) fixed by \(\nu\). The [full-content-eight shift formula](lattice-order-eight-defect.md#full-content-eight-shift) allows a characteristic vector \(w\in P\) to be chosen so that \(h=w/16\) exactly. Changing the representative by \(K^*=P/8\) just changes \(w\) by an even vector. Set

\[
\chi(k)=e^{2\pi iB(h,k)}=(-1)^{C(k,k)}\qquad(k\in K).
\]

For \(f\in F\), put \(k=f+\nu f\). Then

\[
B(k,k)=2B(f,f)+2B(f,\nu f).
\]

The left side is divisible by eight and \(B(f,f)\) is even, so \(B(f,\nu f)\) is even. The standard-lift square sign is consequently trivial on \(V_F\). Including the fixed shift gives

\[
\boxed{
\psi_2(f)=\chi((1+\nu)f)
=e^{2\pi iB(w/8,f)}.
}
\tag{12}
\]

The first graph projects onto \(A_K[2]\), hence \((1+\nu)F=K\). Thus \(\psi_2\) is trivial exactly when \(P\) is even; otherwise its kernel has index two in \(F\).

For \(q\in Q\), put \(k=(1+\nu+\nu^2+\nu^3)q\). The norm identity is

\[
B(k,k)=4B(q,q)+8B(q,\nu q)+4B(q,\nu^2q).
\]

Again the left side is divisible by eight and the first two terms are divisible by eight, so \(B(q,\nu^2q)\) is even. Restricting the standard lift to \(V_Q\) and using its fourth-power formula therefore gives

\[
\boxed{
\psi_4(q)=\chi((1+\nu+\nu^2+\nu^3)q)
=e^{2\pi iB(w/4,q)}.
}
\tag{13}
\]

For completeness, the trace in (13) maps \(Q\) onto \(K\). Primitivity gives \(\pi_KQ^*=K^*\); the inclusion \(2Q^*\subset Q\) then yields \(K/4=2K^*\subset\pi_KQ\). Conversely the trace maps \(Q\) into \(K\), so \(\pi_KQ\subset K/4\). Hence equality holds. The character \(\psi_4\) is therefore trivial exactly when \(P\) is even, and otherwise has an index-two kernel. It is always trivial on \(F\perp S\).

The power signs used here are [Gemünden–Keller, Theorem 3.3, equation (11)](https://arxiv.org/html/1802.10581v1#S3.SS2), applied to the restrictions to \(F\) and \(Q\). These formulas retain the actual cancelling shift when the original standard lift has order sixteen.

## Defect-one boundary

Suppose \(D_4=1\). The primitive complement \(T\) has elementary discriminant and determinant \(2^{4u}\), so all its Smith factors are two. Hence \(T=\sqrt2J_T\) with \(J_T\) integral unimodular.

On \(T\), the polynomial of \(\nu\) is \(x^4+1\). Over \(\mathbb Z_2\), the ring \(\mathbb Z_2[\zeta_8]\) is a discrete valuation ring: after substituting \(x=1+y\), \(x^4+1=y^4+4y^3+6y^2+4y+2\) is Eisenstein. The torsion-free module \(J_T\otimes\mathbb Z_2\) is consequently free of rank \(u\) over this ring. Modulo two, \(\nu-1\) has exactly \(u\) Jordan blocks of size four.

The unimodular glue identifies \(A_Q\) and \(A_T\) equivariantly. Comparing with (11) gives

\[
\boxed{u=r,\qquad a=0,\qquad b=e=c.}
\tag{14}
\]

The last equality follows from \(b+e-2c=0\) and \(c\le\min(b,e)\). In particular \(t=r+b\), and \(b>0\) is compatible with \(D_4=1\).

There is one useful exclusion within this boundary. If \(Q\) also has content two, (10) and (14) force \(b=0\) and \(s=r\). Then \(r=t=s=u=3n\). The actual type congruence from the full-content-eight theorem is

\[
r+4t+6s+11u\equiv0\pmod8.
\]

It becomes \(66n\equiv0\pmod8\), so \(4\mid n\). Thus at odd \(n\), defect one forces \(Q\) to have content one. This does not force an odd pairing on the smaller lattice fixed pointwise by \(g^2\).

## Even charge at defect one

There is a stronger consequence of (14) for the quarter-twisted momentum sum. Since \(c=b\), the second glue projects onto all of \(A_F[2]\). Its inverse image in \(F^*\) is exactly \(F/2\): the lattice \(F\) has even pairings, so \(F/2\subset F^*\). Therefore

\[
\pi_FQ=F/2.
\]

For every \(v\in N\), choose \(q_v\in Q\) with \(\pi_Fq_v=v/2\). It has zero \(K\)-component. Equation (13) consequently gives \(\psi_4(q_v)=1\). Writing \(Q_0=\ker\psi_4\), this proves the exact statement

\[
N\cap2\pi_N(Q_0)=N.
\]

Put \(z=w/4\), the fixed shift of \(g^4\) relative to a standard lift of \(\nu^4\). Its twisted momenta lie in \(Q^*-z\). For any such momentum \(p\) lying in \(F_{\mathbb R}\), the \(S\)-component of \(q_v\) is perpendicular to \(p\), and \(B(q_v,z)=0\). Thus

\[
\boxed{B(v,p)=2B(q_v,p)=2B(q_v,p+z)\in2\mathbb Z
\qquad(v\in N,\ p\in(Q^*-z)\cap F_{\mathbb R}).}
\tag{15}
\]

This uses the exact phase and projection; it does not require \(P\) to be even.

## Actual odd-parameter boundary

Use the [reviewed Leech action](lattice-order-four-shift.md#actual-example-without-an-odd-minus-one-pairing) \(\nu_0\), with \((r,t,s)=(0,8,8)\), minus-one lattice \(\sqrt2E_8\), and an actual order-four type-zero standard lift of twisted weight \(5/4\). Let \(J\) be the coordinate fourvolution of \(E_8\) from the [order-eight sharp example](lattice-order-eight-defect.md#actual-sharp-example), with \(J^2=-1\). Its standard lift has order four and twisted weight \(3/8\).

Take

\[
L=E_8^8\perp\mathrm{Leech}\perp E_8^4,
\qquad
\nu=(12345678)\perp\nu_0\perp J^{\oplus4}.
\]

The product of the ordinary tensor permutation and these standard lifts has actual order eight. Its parameters and twisted weight are

\[
n=5,\qquad(r,t,s,u)=(8,16,32,8),
\qquad \rho_g=\frac{21}{8}+\frac54+4\frac38=\frac{43}{8},
\]

so it has type zero. Direct fixed-space calculation gives

\[
K=\sqrt8E_8,\qquad
N=\sqrt8E_8\perp\sqrt2E_8,
\qquad
F=2E_8^2\perp\sqrt2E_8,
\]

\[
Q=(\sqrt2E_8)^4\perp\mathrm{Leech}\perp E_8^4.
\tag{16}
\]

Thus \(K\) has content eight, \(N\) has content two, and \(F/\sqrt2\) has determinant \(2^{16}\), agreeing with (3). The lattice \(Q\) has rank 88 and determinant \(2^{32}\); its primitive complement has rank 32. Therefore

\[
D_4=2^{(32-32)/2}=1.
\]

This realizes (14) with \(a=0\), \(b=e=c=8\), and \(u=r=8\). Here \(P=E_8\) is even, so both phases (12)–(13) are trivial. The example disproves automatic evenness of \(D_4\), including under odd \(n\) and content-two minus-one pairing. It is not a counterexample to Lin–Pei or to square-orbifold divisibility.

## Review

The order_eight_square_glue agent independently derived the first and second discriminant descriptions, the action in (6), the Jordan ranks in (11), the content criterion (10), and the defect-one collapse. The supervising derivation independently checked those statements and derived both actual power phases. The fresh order_eight_fixed_whole_review agent passed the assembled structural note, directly checked the power-sign source, and arranged a separate review of the actual example. The order_eight_square_glue agent independently passed the subsequently added projection and even-charge statement (15). The final assembled readback by order_eight_fixed_whole_review also passed, including (15) for odd as well as even (P). **Final review: PASS.**
