# Divided higher Zhu source

Author derivation, 2026-10-25, continuing from clean `564cb86`. The [entry](../ENTRY.md), the status next step, and the [full nodal character lift](full-nodal-character-lift.md) were read in full. A specific divided higher-Zhu transition gives an actual family in the secondary kernel \(\mathcal K_2\), with an explicit actual compensator and zero source. The relation applies to every actual projected input and every actual vacuum-Virasoro label, in all conformal weights. It does not identify the entire secondary kernel with this family.

The inputs are the [integral higher Zhu product](higher-zhu-relative-trace.md), [actual mixed row and bottom trace](nodal-bottom-trace.md), and the [secondary-kernel criterion](full-nodal-character-lift.md#the-actual-three-character-criterion). The argument uses finite mode identities. No independent review, VOA-family scan, or assertion of integral orthogonal projection is used.

## An actual divided transition

Retain \(S,F\), \(c=24n\), \(\kappa=12n\), \(\nu=n/12\), \(3\nmid n\), and \(V_2=F\omega\). Let \(\mathcal W\) be the rational vacuum Virasoro summand and

\[
\mathcal K=(\pi(A+C))_{>0},\qquad C=L\cap3U.
\tag{1}
\]

For a homogeneous state \(a\) of weight \(p\), the ordinary integral higher Zhu product is

\[
a*_N b=\sum_{m=0}^{N}(-1)^m\binom{N+m}{N}
\operatorname{Res}_{z=0}
\frac{(1+z)^{p+N}}{z^{N+m+1}}Y(a,z)b\,dz.
\tag{2}
\]

Subtracting the two kernels for \(N=2\) and \(N=1\) gives the exact coefficient identity

\[
\boxed{
a*_2b-a*_1b=3\Delta_2(a,b),
\qquad
\Delta_2(a,b)=\operatorname{Res}_{z=0}
\frac{(1+z)^{p+1}(z+2)}{z^5}Y(a,z)b\,dz.
}
\tag{3}
\]

In fact, after factoring \((1+z)^{p+1}\), the difference of the scalar kernels is

\[
(1+z)(z^{-3}-3z^{-4}+6z^{-5})
 -(z^{-2}-2z^{-3})=3z^{-4}+6z^{-5}.
\]

Thus \(\Delta_2\) is an actual integral residue operation. Equation (3) divides a known coefficientwise factor before applying it to a lattice; it does not divide a relation inside a torsion quotient.

Take a homogeneous label \(a\in A\cap\mathcal W\) and a homogeneous \(b\in\mathcal K\). Choose an actual preimage \(\widetilde b\in A+C\) with \(\pi\widetilde b=b\). Every mode of \(a\) preserves \(A+C\), and \(\pi\) commutes with the modes of \(a\), since \(a\) belongs to the vacuum Virasoro algebra. Consequently

\[
\boxed{\Delta_2(a,b)=\pi\Delta_2(a,\widetilde b)\in\mathcal K.}
\tag{4}
\]

Positive weights are preserved in (3): the largest exponent of \(z\) in its numerator is \(p+2\), so its smallest output weight is \(\operatorname{wt}(b)+2\). The weight-one case is absent by \(V_1=0\).

## The three universal trace coefficients

For homogeneous positive states \(a,b\in\mathcal W\), of weights \(p,q\), set

\[
\begin{aligned}
C(a,b)&=\sum_{i\ge0}\binom{p+1}{i}a_i b,\\
J(a,b)&=C(a,b)+C(b,a).
\end{aligned}
\tag{5}
\]

These are finite sums of actual modes whenever the corresponding mixed lattice labels are actual. Let \(T_j\) denote the universal Verma trace at level \(j\), with highest-weight variable \(x\), and let \(P=T_0\). Then

\[
\boxed{
P\Delta_2(a,b)=0,\qquad
T_1\Delta_2(a,b)=0,\qquad
T_2\Delta_2(a,b)=P J(a,b).
}
\tag{6}
\]

The first two equalities follow from the higher-Zhu zero-mode identity on levels zero and one: both products in (3) act there as \(o(a)o(b)\). The last equality has a finite trace derivation, which also fixes its coefficient.

Write a lowering mode of degree \(r\) as \(a_{p-1+r}\), and its raising counterpart as \(a_{p-1-r}\). In the zero-mode iterate for \(a*_1b\), the coefficient of a lowering/raising pair of degree one is zero, and that of degree two is \(-3\). For the first half of the iterate, the latter coefficient is

\[
\binom{p+1}{2}-(p+1)(p-2)+\binom{p-1}{2}
 -2(p+1)+2(p-2)=-3.
\tag{7}
\]

For the second half, coefficient extraction from

\[
\sum_{i=0}^{p+1}(-1)^i\binom{p+1}{i}(1+z)^{i-2-m}
=(-z)^{p+1}(1+z)^{-2-m},\qquad m=0,1,
\]

gives the same degree-two coefficient \(-(1+2)=-3\), while the degree-one coefficient vanishes. All terms lowering by more than two kill a level-two input. Since \(*_2\) acts as the product of zero modes on level two, (3) therefore gives

\[
\begin{aligned}
T_2\Delta_2(a,b)
={}&\operatorname{Tr}_{2}
\bigl(a_{p-3}b_{q+1}+b_{q-3}a_{p+1}\bigr)\\
={}&\operatorname{Tr}_{0}
\bigl(b_{q+1}a_{p-3}+a_{p+1}b_{q-3}\bigr).
\end{aligned}
\tag{8}
\]

The second equality is rectangular trace cyclicity between levels zero and two. On a highest line, the lowering factor on the right kills the input when commuted past the raising factor. The mode commutator gives

\[
\begin{aligned}
[a_{p+1},b_{q-3}]
&=\sum_{i\ge0}\binom{p+1}{i}(a_i b)_{p+q-2-i}\\
&=o(C(a,b)).
\end{aligned}
\tag{9}
\]

This proves the third equality in (6), without a Gram inverse or a highest-weight specialization.

## The vacuum channel and actual source

Use the scalar functionals from the bottom-trace theorem,

\[
s(a)=\operatorname{coeff}_{\omega}(a)\quad\text{if }p=2,
\qquad s(a)=0\quad\text{if }p>2,
\]
\[
r(a)=\operatorname{coeff}_{\mathbf1}(a_{p+1}\omega).
\tag{10}
\]

Applying the same finite identity (8) to the physical grade-two line \(F\omega\), instead of a Verma level, leaves only the actual vacuum channel. Creation from the vacuum gives \(a_{p-3}\mathbf1=s(a)\omega\), so

\[
\boxed{
\mathcal E\Delta_2(a,b)=s(a)r(b)+s(b)r(a)
=\operatorname{pr}_0J(a,b).
}
\tag{11}
\]

The last equality follows directly from (5): a vacuum component of \(C(a,b)\) is possible only when \(q=2\), and it then equals \(s(b)r(a)\).

For the actual label and input in (4), the established row bounds give

\[
s(a),s(b)\in S,\qquad r(a),r(b)\in3S.
\]

Thus

\[
\boxed{\mathcal E\Delta_2(a,b)\in3S,\qquad
\nu\mathcal E\Delta_2(a,b)\in S.}
\tag{12}
\]

This retains the vacuum return: it is not set to zero over \(F\), and is exactly \(2\kappa\) when \(a=b=\omega\). The factor of three in (12) comes from the actual ideal and mixed-row estimates on \(r\).

## The actual secondary-kernel triple

The compensator in (6) is actual as well. For the first term of (5), use \(a\in A\cap\mathcal W\) and its action on \(A+C\). For the reversed term, skew symmetry writes every mode of \(Y(\widetilde b,z)a\) as a finite sum of divided translations of modes of \(Y(a,-z)\widetilde b\). These are still in \(A+C\). Since the projection commutes with those operations,

\[
J(a,b)\in\pi(A+C),\qquad
J(a,b)_+:=J(a,b)-\operatorname{pr}_0J(a,b)\mathbf1\in\mathcal K.
\tag{13}
\]

This does not require multiplication of two arbitrary projected lattice elements.

Put

\[
\boxed{
v=\Delta_2(a,b),\qquad w=0,\qquad k_0=-J(a,b)_+.
}
\tag{14}
\]

By (6), \(Pv=T_1v=0\). Therefore \(Dv=0\). The full nodal definition of \(G\), and the highest-weight-zero exact sequence used there, give

\[
Gv=T_2v-\mathcal E(v)=P J(a,b)_+.
\tag{15}
\]

Equations (13)–(15) prove the exact secondary relations

\[
\boxed{Pv=0,\qquad Pw=-Dv,
\qquad Pk_0+Dw+Gv=0.}
\tag{16}
\]

Thus (14) is an actual kernel triple for the three-character map, and (12) proves that its prescribed source vanishes. Every finite \(S\)-linear combination of such triples retains these properties.

This is an actual first division of a higher-Zhu transition, valid for arbitrary actual inputs in \(\mathcal K\) and arbitrary actual vacuum-Virasoro labels. It uses neither a coordinate-only assumption on the input nor the old restriction \(h_0=0\) to test the compensator. The result does not assert that every element of \(\mathcal K_2\) is generated by these triples. Relations between other projected lattice states, or further divisions lacking a coefficientwise integral formula, still require an actual membership and source argument.

## Stress-label saturation

When the first label is \(\omega\), actual membership alone controls every further division of the source. More precisely, let \(u\in\mathcal W_b\) be any homogeneous rational state of positive weight. No lattice membership is assumed for \(u\). Then

\[
\boxed{\Delta_2(\omega,u)\in\mathcal K
\quad\Longrightarrow\quad
\mathcal E\Delta_2(\omega,u)\in3S.}
\tag{17}
\]

The coefficient formula in (3) specializes to

\[
\Delta_2(\omega,u)
=(2L_{-6}+7L_{-5}+9L_{-4}+5L_{-3}+L_{-2})u.
\tag{18}
\]

Since \(\mathcal K\) is graded, the hypothesis implies that both \(L_{-2}u\) and \(5L_{-3}u\) lie in \(\mathcal K\). Invariance and the Virasoro commutator give the exact row identity

\[
r(L_{-m}u)=(-1)^m(b+2m)r(u),\qquad m\ge1.
\tag{19}
\]

Indeed, write \(r(u)=(-1)^bB(L_{-b}\mathbf1,u)\) and commute \(L_m\) past \(L_{-(b+m)}\) on the vacuum. The actual row bound \(r(\mathcal K)\subseteq3S\), applied to the two selected components of (18), gives

\[
(b+4)r(u)\in3S,\qquad 5(b+6)r(u)\in3S.
\]

The two integer coefficients cannot both vanish modulo three. Thus \(r(u)\in3S\). Equation (11) says that the source is \(r(u)\) for \(b>2\), and \(2r(u)\) for \(b=2\), proving (17). The weight-one space is zero.

In particular, replacing \(u\) by \(3^{-e}u\) proves (17) at every division depth \(e\ge0\). Any further divided stress-label transition that is actual has zero source; if its compensator is also actual, its full secondary-kernel triple therefore passes the source test. This does not assert that the compensator is actual merely from membership of \(\Delta_2(\omega,u)\). The [homogeneous saturation note](nodal-homogeneous-saturation.md) proves complementary all-depth statements for the two original nodal generator columns.
