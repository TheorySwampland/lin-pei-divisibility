# Selected relative lift and exterior OPE comparison

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full. This note gives two actual comparisons for the operator \(\mathcal K^\circ\) from the [selected characteristic calculation](selected-relative-characteristic.md), without imposing the excluded full ordinary Ward lift.

First, the integral critical projector gives an unconditional relative perfect endomorphism class whose actual row evaluation is precisely \((A_n,\mathcal K_n^\circ)\). This removes the unit pairing-value hypothesis from that particular relative lift, without claiming an integral Morita equivalence. Second, an integral higher-star filter produces an actual tensor-product state whose action on the alternating module has trace \(c_2(\mathcal K_n^\circ)\). A quotient dual and a finite OPE collision boundary preserve that trace with coefficient one. The exact factor-two and diagonal corrections are retained.

These comparisons preserve the two selected characteristic bits; neither makes them vanish. The full relative endomorphism class cannot vanish when \(A_n\ne0\), so an unqualified endomorphism null-homotopy would itself be a stronger false target.

## The selected operator and its actual row

Work over the supplied DVR \(R\) above two, with odd \(n\), and retain

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad I_4=A\cap4U,
\qquad P=A_n,
\qquad d=\operatorname{rank}_R P,
\qquad \nu=n/12.
\tag{1}
\]

The actual operator is

\[
\mathcal K^\circ
=(2L_0+6n+3)L_{-2}L_2+3L_0^2+(24n+6)L_0.
\tag{2}
\]

It kills the vacuum, preserves every grade, is self-adjoint for \(B\), and has image in \(I_4\). Write \(T=\mathcal K_n^\circ\). The preceding note established

\[
\det(1-tT)\equiv(1-t)^d\pmod4.
\tag{3}
\]

We use (3) rather than repeat its determinant proof. It gives the two selected bits

\[
q_1=\operatorname{Tr}(T\bmod2)=d\bmod2,
\qquad
q_2=\operatorname{Tr}(\wedge^2(T\bmod2))
=\binom d2\bmod2.
\tag{4}
\]

Their representatives \(\epsilon_i\in\{0,1\}\) recover the full value \(\nu d=\nu(\epsilon_1+2\epsilon_2)\bmod R\). No parity conclusion is assumed.

Let \(j:P\to P^*\) be \(j(v)=B(v,-)\), and put \(Q=j(P)\). Although \(j(P)\) need not be all of \(P^*\), the map \(j:P\to Q\) is an isomorphism of finite free \(R\)-modules. This actual annihilation-row lattice will be used below.

## An unconditional relative endomorphism lift

Let \(B_n\) be the actual physical zero-mode order on grades at most \(n\), and let \(C_n\) be its critical projection on \(P\). These are associative operator orders; no associativity of an unsaturated Zhu presentation is needed. The [integral critical projector](selected-scalar-channel.md) supplies a central idempotent \(e_n\in B_n\) acting as the identity on grade \(n\) and as zero on every lower grade. Consequently the physical order splits exactly:

\[
\boxed{
B_n\cong B_{n-1}\times C_n,
\qquad B_ne_n\cong C_n.
}
\tag{5}
\]

The integral ordinary-word compression puts (2) in the physical order. Thus

\[
a=e_n\mathcal K^\circ\in B_ne_n\cong C_n
\]

is an actual critical operator, equal to \(T\) on \(P\). Right multiplication \(R_a\) is a left \(C_n\)-linear endomorphism of the regular module. Since \(C_n=B_ne_n\) is projective as a left \(B_n\)-module, the class

\[
\boxed{
\kappa^\circ=[(C_n,R_a)]-[(C_n,0)]
}
\tag{6}
\]

is a genuine reduced relative perfect endomorphism class for \(B_n\to B_{n-1}\). The product decomposition (5) identifies the relative perfect endomorphism category with that of \(C_n\). No unit pairing value in \(B(P,P)\) is required.

The row lattice \(Q\) is an actual right \(C_n\)-module. Opposite-state adjoints preserve the physical order, and

\[
j(v)c=j(c^\dagger v).
\tag{7}
\]

There is therefore a well-defined functor

\[
\Phi=Q\otimes_{C_n}^{\mathbf L}-:
\operatorname{Perf}(C_n)\longrightarrow\operatorname{Perf}(R).
\tag{8}
\]

This requires neither \(C_n\)-flatness nor \(C_n\)-projectivity of \(Q\). A finite projective \(C_n\)-module is a direct summand of \(C_n^r\); tensoring that splitting sends it to an \(R\)-projective summand of \(Q^r\). Applying this to a bounded projective complex proves (8), including its endomorphisms and homotopies.

On the selected regular object, the functor gives \((Q,q\mapsto qa)\). Since \(T^\dagger=T\), equation (7) makes \(j:P\to Q\) an exact intertwiner with \(T\). Hence

\[
\boxed{
\Phi(\kappa^\circ)
=[(P,T)]-[(P,0)].
}
\tag{9}
\]

This is an equality of actual endomorphism classes on the specified free carrier, stronger than a generic determinant comparison. It is a row evaluation, not an asserted Morita equivalence.

The discriminant remains visible in the right-module sequence

\[
0\longrightarrow Q\longrightarrow P^*
\longrightarrow P^\#/P\longrightarrow0.
\tag{10}
\]

Tensoring (10) with a perfect \(C_n\)-object gives an endomorphism-compatible triangle of perfect \(R\)-complexes. Its last term is torsion and has ordinary characteristic series one; its actual discriminant module and induced endomorphism have not been removed. For the selected regular object, this is simply the complex \([Q\to P^*]\) with its right-\(a\) action.

Directly forgetting \((C_n,R_a)\) to \(R\) would give a different multiplicity. Generic holomorphicity gives \((C_n)_K=\operatorname{End}_K(P_K)\), so

\[
\det(1-tR_a|_{C_n})=\det(1-tT|_P)^d.
\tag{11}
\]

Its selected second ghost is \(d^2\pmod4\), which loses the residual \(d\equiv2\pmod4\) case. The actual row evaluation (9) retains \(d\) instead.

Exterior square is taken after (9), on the free degree-zero \(R\)-module \(P\). It is not declared an additive operation on noncommutative \(C_n\)-modules. The term \(X\otimes Y\) in
\(\wedge^2(X\oplus Y)=\wedge^2X\oplus(X\otimes Y)\oplus\wedge^2Y\)
retains the characteristic carry.

## An integral energy filter for actual states

There is a useful new native construction that realizes this exterior operation by a tensor-product state. For a homogeneous state \(b\) of weight \(h\), use energy-shift notation

\[
\mathsf J_\ell(b)=b_{h-1-\ell}.
\]

For an integer \(N\ge0\), form the actual higher-star product

\[
\mathcal D_N(b)=b*_N\mathbf1.
\]

The definition and creation give the finite integral state sum

\[
\mathcal D_N(b)
=\sum_{i=0}^N(-1)^i\binom{N+i}{i}
\sum_{j\ge0}\binom{h+N}{N+i-j}T^{[j]}b,
\tag{12}
\]

where \(T^{[j]}\) denotes the supplied divided translation. Translation covariance gives

\[
\mathsf J_\ell(T^{[j]}b)
=(-1)^j\binom{h+j-1-\ell}{j}\mathsf J_\ell(b).
\]

The inner sum of coefficients in (12) is the coefficient of \(x^{N+i}\) in
\((1+x)^{h+N}(1+x)^{-h+\ell}\), hence is \(\binom{N+\ell}{N+i}\). The resulting exact identity is

\[
\boxed{
\mathsf J_\ell(\mathcal D_Nb)
=F_N(\ell)\mathsf J_\ell(b),
\qquad
F_N(\ell)=(-1)^N\binom{N+\ell}{N}\binom{\ell-1}{N}.
}
\tag{13}
\]

Indeed,
\(\binom{N+i}{i}\binom{N+\ell}{N+i}
=\binom{N+\ell}{N}\binom\ell i\),
and the finite alternating binomial sum is \((-1)^N\binom{\ell-1}{N}\). These polynomial identities hold also for negative integer \(\ell\). Every coefficient is integral; no divided scalar in \(R\) is used. Since the answer is independent of \(h\), (13) extends to inhomogeneous states.

In particular,

\[
F_N(0)=1,
\qquad F_N(\ell)=0\quad(0<|\ell|\le N).
\tag{14}
\]

Choose an integral state \(b\) whose critical zero mode is \(T\), using the accepted ordinary-word compression of (2). It can be chosen in \(I_4\): every word starts with a conformal-vector input, \(\omega\in I_4\), and the generalized products in the compression preserve this vertex ideal. Put \(N=2n\) and

\[
\boxed{
\alpha=E_{n\mid N}*_0\mathcal D_N(b)\in I_4.
}
\tag{15}
\]

The [full-field projector and star-product identity](projector-holomorphic-relation.md#full-star-product-mode-identity), together with (14), now give literal block control:

\[
\boxed{
\mathsf J_{s-r}(\alpha)|_{A_r}
=\begin{cases}
T,&r=s=n,\\
0,&\text{otherwise},
\end{cases}
\qquad 0\le r,s\le2n.
}
\tag{16}
\]

The common cutoff \(2n\) is essential for this assertion. The filter first removes every nonzero shift inside the cut; multiplication by the projector then removes the other diagonal grades. This does not assume that multiplication by a lower-grade projector alone eliminates every lowering block.

## The actual alternating module and its quotient dual

Form the integral tensor vertex algebra and its actual tensor module

\[
\mathcal A=A\otimes_R A,
\qquad \mathcal U=U\otimes_R U,
\]

and let \(\sigma\) exchange the two factors. The fixed vertex algebra \(\mathcal A^+=\mathcal A^\sigma\) acts on

\[
\mathcal F=\operatorname{im}(1-\sigma)\mathcal A
=\ker(1+\sigma)\mathcal A.
\tag{17}
\]

The equality follows on tensor bases over the characteristic-zero torsion-free ring \(R\). The perfect graded dual of \(\mathcal F\) is the actual quotient module

\[
\boxed{
\mathcal Q=\mathcal U/\mathcal U^\sigma.
}
\tag{18}
\]

Indeed, the annihilator of \(\mathcal F\) under \(B\otimes B\) is exactly \(\mathcal U^\sigma\). The alternating tensor lattice is a direct summand as an \(R\)-module, so the resulting pairing with (18) is perfect. All positive and negative coordinate operators commute with \(\sigma\); the full opposite-coordinate duality descends as well.

On bidegree \((n,n)\), write

\[
F=\operatorname{Alt}(P\otimes P)\cong\wedge^2P,
\qquad Q_{\rm alt}=(U_n\otimes U_n)/(U_n\otimes U_n)^\sigma.
\]

For invariant dual bases \(p_i\in P\), \(u^i\in U_n\), a canonical integral coevaluation is

\[
\boxed{
\sum_{i<j}
(p_i\otimes p_j-p_j\otimes p_i)
\otimes[u^i\otimes u^j].
}
\tag{19}
\]

The pairing coefficient is one. The expression is basis independent because it is the coevaluation of the perfect duality (18).

The use of a quotient dual is necessary. Integral alternating dual states give

\[
(B\otimes B)
\bigl(p_i\otimes p_j-p_j\otimes p_i,
u^k\otimes u^l-u^l\otimes u^k\bigr)
=2\delta_{(i,j),(k,l)}.
\tag{20}
\]

The natural inclusion followed by quotient identifies the map from alternating dual states to \(Q_{\rm alt}\) with multiplication by two on \(\wedge^2U_n\). Thus there is an exact sequence

\[
\boxed{
0\longrightarrow\operatorname{Alt}(U_n\otimes U_n)
\longrightarrow Q_{\rm alt}
\longrightarrow\wedge^2(U_n/2U_n)
\longrightarrow0.
}
\tag{21}
\]

The last term records exactly the missing second bit. Replacing (19) by an alternating-state coevaluation multiplies the trace by two.

Two other tempting replacements have different diagonal terms. With \(k=R/2R\) and \(\operatorname{Fr}_k^*\) denoting scalar pullback by Frobenius, there are exact sequences

\[
0\longrightarrow\operatorname{Fr}_k^*(U_n/2U_n)
\longrightarrow (U_n\otimes U_n)/(1+\sigma)(U_n\otimes U_n)
\longrightarrow Q_{\rm alt}\longrightarrow0,
\tag{22}
\]

\[
0\longrightarrow F/2F
\longrightarrow(\overline P\otimes_k\overline P)^\sigma
\longrightarrow\operatorname{Fr}_k^*\overline P
\longrightarrow0,
\qquad\overline P=P/2P.
\tag{23}
\]

These follow directly from diagonal and off-diagonal tensor bases. The diagonal map is Frobenius-semilinear, which accounts for the displayed pullback even when \(k\) is not a field. Under \(T\otimes T\), its trace is \((\operatorname{Tr}\overline T)^2=q_1\). Signed coinvariants and invariants taken only after reduction therefore cannot be substituted for the integral alternating carrier without retaining this first-bit contribution.

## An actual invariant state realizes the second bit

Use the localized state (15) to form

\[
\boxed{
s=\alpha\otimes\alpha
\in\mathcal A^+\cap(I_4\otimes I_4).
}
\tag{24}
\]

On a tensor-product field, the total zero mode is the sum of pairs of opposite energy shifts. Every input and output grade in a block of total degree at most \(2n\) lies in the cutoff of (16). Thus only the pair of zero shifts at bidegree \((n,n)\) survives. Consequently

\[
o(s)|_{P\otimes P}=T\otimes T,
\]

and \(o(s)\) is zero on every other bidegree of total grade at most \(2n\). In particular it kills the vacuum. Its action on the actual alternating module gives

\[
\boxed{
\operatorname{Tr}_{\mathcal F_{2n}}o(s)
=\operatorname{Tr}_{\wedge^2P}(\wedge^2T)
=c_2(T).
}
\tag{25}
\]

All other bidegree summands of \(\mathcal F_{2n}\) have zero action. This is a physical state zero-mode trace, rather than an exterior operation proposed only on matrices or a representation after reduction.

In the even-rank branch, (3) gives an immediate exact normalization:

\[
\boxed{
d\in2\mathbb Z
\quad\Longrightarrow\quad
\frac{2n}{12}\operatorname{Tr}_{\mathcal F_{2n}}o(s)
=\nu d\pmod R.
}
\tag{26}
\]

Indeed, the left side is \(2\nu c_2(T)\equiv\nu d(d-1)\), and \(d(d-1)\equiv d\pmod4\) for even \(d\). Thus the residual phase is the actual energy-weighted trace on this alternating carrier, with its quotient dual, rather than the vacuum scalar of the original defect.

For all ranks there is an exact tensor comparison retaining the full phase. The ordinary tensor trace, the alternating trace, and the crossed contraction satisfy

\[
\boxed{
\operatorname{Tr}_{P\otimes P}\bigl(\sigma(T\otimes T)\bigr)
=\operatorname{Tr}_P(T^2)
=(\operatorname{Tr}_P T)^2-2c_2(T).
}
\tag{27}
\]

This follows on integral dual bases, without dividing by two. The crossed coevaluation uses \(u^j\otimes u^i\) against \(p_i\otimes p_j\), so it is actual tensor sewing data. Using (3), equation (27) yields

\[
\boxed{
\nu\operatorname{Tr}_{P\otimes P}\bigl(\sigma\,o(s)\bigr)
=\nu d\pmod R.
}
\tag{28}
\]

For even \(d\), the uncrossed tensor contribution \(\nu(\operatorname{Tr}T)^2\) is integral, and the alternating term is precisely what remains. Omitting that term would reproduce the rank-square loss in (11).

## A quotient OPE and its finite collision boundary

The dual in (18) participates in an actual integral mixed OPE. Let \(\operatorname{Alt}(\mathcal U)=\operatorname{im}(1-\sigma)\mathcal U\). The ambient opposite mixed product descends to

\[
\boxed{
Y:\mathcal Q\times\mathcal F
\longrightarrow
\bigl(\mathcal U/\operatorname{Alt}(\mathcal U)\bigr)((z)).
}
\tag{29}
\]

To check independence of the first lift, change it by an invariant tensor. Its product with an alternating tensor is alternating, by \(\sigma\)-equivariance, and therefore vanishes in the displayed quotient. The target retains its vacuum line. Its geometric two-point contraction, with the full opposite insertion, is the perfect pairing (18). No raw highest OPE coefficient of a nonprimary state is identified with \(B\).

There is also a finite native current-to-collision relation realizing (25). For each homogeneous component \(s_h\) of (24), use the actual three-input kernel

\[
\frac{(z_1-z_2)^{h-1}}{z_2-z_3}.
\tag{30}
\]

The integral creation calculation from the [cotangent collision comparison](cotangent-cyclic-tensor.md) gives, with its fixed face order,

\[
\boxed{
d_2(s_h\otimes f\otimes\mathbf1; (30))
=(s_h\otimes f;x^{h-1})
-(o(s_h)f\otimes\mathbf1;x^{-1}).
}
\tag{31}
\]

The \(13\) face vanishes by creation; the \(23\) face is the ordered action; the \(12\) face is the residue \(\operatorname{Res}_x x^{h-1}Y(s_h,x)f=o(s_h)f\). The kernel has at most a simple pole and all coefficients are integral.

Pair (31) at infinity with the quotient dual (18), retaining the actual opposite-coordinate transport, and sum the coevaluation (19) and the homogeneous components of \(s\). Both faces have value

\[
\operatorname{Tr}_{\mathcal F_{2n}}o(s)=c_2(T).
\tag{32}
\]

The quotient is legitimate throughout: \(s_h\) is invariant and every state obtained from \(f\) on either face remains alternating, so invariant changes of a dual lift annihilate it. The coefficient in (32) is one, not two. Thus (31) is an actual OPE relation preserving the second bit. It transports the value to the fused-state face; it does not show that face is a boundary with zero selected value.

## The exact remaining gap

The unconditional relative lift (9), the actual tensor state (24), the quotient OPE (29), and the finite collision relation (31) provide native data for the selected characteristic operation. The factor-two obstruction is the explicit torsion quotient (21); the extra diagonal first bit in two other carriers is retained in (22)–(23).

The entire relative class (6) cannot be null when \(d>0\). If it were, applying (9) and the characteristic determinant after reduction modulo two would give \((1-t)^d=1\). This is impossible: the left side has degree \(d\) and unit leading coefficient. Even when \(4\mid d\), only the first two two-typical characteristic coordinates vanish; the full characteristic series does not. Consequently a full endomorphism null-homotopy of this single class, integrally or modulo two, is not the needed theorem.

What remains is a selected relation with additional characteristic contributions, or a comparison justified specifically at the length-two characteristic level, that cancels the value retained in (26) or (28). Neither the local collision boundary nor the relative row evaluation supplies that cancellation. The ordinary full Ward lift remains excluded, and no Lin–Pei divisibility assertion is added here.
