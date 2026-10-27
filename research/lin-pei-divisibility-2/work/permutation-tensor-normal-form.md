# Integral permutation tensor normal form

Research date: 2026-10-27, batch 43. The [entry](../ENTRY.md) and current next step were read in full. Every presented invariant tensor state has a finite reduction to a single-slot orbit sum by actual permutation-twisted circles. The number of reduction stages is at most the number of tensor factors minus one. Every division is by the unit permutation length, no state weight increases, and all nonprimary outputs remain.

This is a constructive source normal form. It does not by itself prove that the resulting single-slot class has a choice-independent return to the seed quotient. It also does not identify magnetic-extension circles with permutation-twisted tensor circles. The last section gives an actual neutral state showing that the latter containment fails even in the generic fiber, including at the selected higher level.

## Actual tensor source

Let \(A\) be the fully coordinate-stable seed order over the characteristic-zero DVR \(R\), and let \(m\in R^\times\). After the unramified extension adjoining \(\zeta_m\), set

\[
T_A=A^{\otimes m},
\qquad g=(0\ 1\ \cdots\ m-1),
\qquad
\mathsf S_g(v)=\sum_{b=0}^{m-1}g^bv.
\tag{1}
\]

All slot indices are taken modulo \(m\). For a seed state \(u\), write \(u^{(i)}\) for its insertion in slot \(i\), and put \(\mathsf S(u)=\sum_i u^{(i)}\). Let \(O_g^{\mathrm{pres}}(T_A)\) contain the actual generalized twisted circles used in the [complete formal source](permutation-formal-circle-source.md). In this reduction only their first nonfixed circle is needed.

For homogeneous \(u\in A_h\) and \(1\le r<m\), define the integral seed operation

\[
K_r(u,v)
=\operatorname{Res}_z
\frac{(1+z)^{h-1+r/m}}zY(u,z)v
=\sum_{a\ge0}\binom{h-1+r/m}{a}u_{a-1}v.
\tag{2}
\]

The sum is finite for fixed states. Its scalar coefficients are integral because \(m\) is a unit. If \(v\) has weight \(d\), every output in (2) has weight \(h+d-a\le h+d\). The output can be inhomogeneous and is retained in full.

## One occupied-slot reduction

Let \(S\subset\mathbb Z/m\) be a nonempty proper set containing \(0\), and let

\[
v=\bigotimes_{j\in S}v_j^{(j)}
\tag{3}
\]

denote a pure tensor with homogeneous positive-weight labels in the displayed slots and vacuum in all other slots. Products in (3) indicate disjoint tensor insertions. Choose an additional homogeneous seed label \(u\in A_h\). For \(i\notin S\), set

\[
X_i=\mathsf S_g(u^{(i)}v).
\tag{4}
\]

This orbit sum has \(|S|+1\) occupied slots. For \(j\in S\), let \(M_{r,j}\) be the orbit sum obtained from (3) by replacing its label \(v_j\) with \(K_r(u,v_j)\):

\[
M_{r,j}
=\mathsf S_g\left(
K_r(u,v_j)^{(j)}
\bigotimes_{\ell\in S\setminus\{j\}}v_\ell^{(\ell)}
\right).
\tag{5}
\]

After splitting the actual weight components of \(K_r\), every term in (5) has at most \(|S|\) occupied slots.

Define the Fourier states

\[
U_r(u)=\sum_{a=0}^{m-1}\zeta_m^{-ar}u^{(a)},
\qquad
V_{-r}(v)=\sum_{b=0}^{m-1}\zeta_m^{br}g^bv,
\tag{6}
\]

and the literal twisted circle

\[
\mathfrak C_r(u;v)
=\operatorname{Res}_z
\frac{(1+z)^{h-1+r/m}}z
Y(U_r(u),z)V_{-r}(v).
\tag{7}
\]

When the new field occupies a vacuum slot, its creation series is \(e^{zT}u\), and the residue in (7) keeps exactly its constant term. When it occupies slot \(j\in S\), the full result is (2). Setting the relative position to \(i=a-b\) therefore proves the exact state equality

\[
\boxed{
\mathfrak C_r(u;v)
=\sum_{i\notin S}\zeta_m^{-ir}X_i
+\sum_{j\in S}\zeta_m^{-jr}M_{r,j}.
}
\tag{8}
\]

No relation has yet been imposed in (8). In particular, the same-slot terms have not been replaced by their vacuum contractions.

Extend the list \(X_i\) by \(X_i=0\) for \(i\in S\). Since \(0\in S\), the Fourier system in (8) has the integral inverse

\[
\boxed{
X_i
=\frac1m\sum_{r=1}^{m-1}(\zeta_m^{ir}-1)
\left(
\mathfrak C_r(u;v)
-\sum_{j\in S}\zeta_m^{-jr}M_{r,j}
\right)
\quad(i\notin S).
}
\tag{9}
\]

Indeed, for nonzero indices \(i,k\), the coefficient of \(X_k\) on the right is

\[
\frac1m\sum_{r=1}^{m-1}
(\zeta_m^{ir}-1)\zeta_m^{-kr}
=\delta_{ik}.
\tag{10}
\]

This uses only the geometric sum for roots of unity. Formula (9) is an actual circle witness reducing one occupied slot, with the sole denominator \(m\).

## Finite normal form and formal family

**Proposition.** Given an actual invariant state together with a finite pure-tensor presentation, formulas (2)–(9) construct a seed state \(a\in A\) and a finite actual twisted-circle expression \(\Xi\) such that

\[
w=\mathsf S(a)+\Xi,
\qquad
\Xi\in O_g^{\mathrm{pres}}(T_A).
\tag{11}
\]

If \(w\) has weight at most \(d\), the produced state \(a\) has weight at most \(d\). The construction uses no inverse pairing or primary projection.

To prove the proposition, average the given tensor presentation by \(m^{-1}\mathsf S_g\). Split each label into its vacuum and positive-weight homogeneous components. A tensor with at least two occupied slots can be cyclically moved so that one retained slot is \(0\). Separate one other label as \(u\), and apply (9). Every resulting \(M_{r,j}\) has one fewer occupied slot. Repeat until only single-slot orbit sums and vacuum terms remain. For the vacuum use \(\mathsf S(\mathbf1)=m\mathbf1\). At most \(m-1\) stages occur along any branch. The weight claim follows from (2).

The same conclusion holds for a noninvariant state after first removing its nonfixed Fourier components. If \(w_r\) is a homogeneous component of nonzero Fourier charge \(r\), then

\[
w_r=w_r\circ_g\mathbf1
\tag{12}
\]

is itself an actual twisted circle. The Fourier projections divide only by \(m\).

For a finite collection of coefficient-finite formal tensor families, apply the same finite recursion to their displayed labels. The occupied-slot count still decreases strictly, independently of conformal weight and formal parameter degree. Inhomogeneous formal labels can be handled without discarding their components by writing (2) as

\[
K_r(u,v)
=\operatorname{Res}_z
\frac{(1+z)^{-1+r/m}}z
Y((1+z)^{L_0}u,z)v.
\tag{13}
\]

Consequently a supplied finite tensor-family presentation gives one finite nested-residue formula for its normal form and all its circle witnesses. No limiting sum along a cycle and no division by a growing mode index are needed. For a completely unspecified infinite state series, the procedure is only coefficientwise until such a finite presentation is supplied; this distinction is the same one required by the [formal certificate convention](formal-coordinate-bottom-certificate.md#a-finite-matrix-format).

The point of (11) is its witnessed spanning statement. Different reduction choices can give different seed representatives whose single-slot difference lies in the twisted relation module. Proving that every such difference returns to the original seed relation module would be an additional injectivity statement. It is not inferred from the normal-form algorithm.

## Interface with the proved circle return

Let \(D_m=\Delta_m(1)\) be the actual seed coordinate automorphism defined in the [unit circle return](permutation-circle-return.md#actual-coordinate-map). The single-slot state lift is

\[
\iota_m(b)=\frac1m\mathsf S(D_m^{-1}b).
\tag{14}
\]

For a particular normal form (11), put \(b=mD_ma\). Then

\[
w-\iota_m(b)=\Xi
\tag{15}
\]

is its explicit tensor-circle witness. This provides a finite source-normal-form step before the [unit algebraic-kernel return](permutation-circle-return.md). The [complete formal Fourier source](permutation-formal-circle-source.md) proves a full original-circle return for its displayed family, including all generalized-circle indices. When the residual source is recognized as that family, its return is therefore available with a uniform witness.

Equation (15) alone is not a claim that an arbitrary magnetic relation has returned to the seed. The [higher-level kernel](permutation-higher-circle-return.md) supplies its own explicit full-circle source at the selected level; it is not obtained by applying this level-zero normal form without changing the source relations. Nor does a state-level lift identify the ordinary Zhu quotient of the fixed algebra with the full permutation-twisted quotient. The latter imposes additional Fourier-circle relations, which a charge-selected bottom need not annihilate.

## Magnetic relation and selected higher level

Here is a concrete obstruction to a universal magnetic-to-tensor relation map. Work in the generic fiber with the actual charged construction

\[
T=V^{\otimes m},\qquad U=T^{\langle g\rangle},\qquad
\mathcal A_m=\bigoplus_{c\in\mathbb Z/m}P^c,
\qquad c_V=24n,\quad h=nm,\quad m>2n.
\tag{16}
\]

The magnetic extension \(\mathcal A_m\) is holomorphic and has conformal vector \(\omega_U\). The ordinary level-zero relation space already satisfies

\[
\omega_U\in O_0(\mathcal A_m),
\qquad
\omega_U\notin O_g(T).
\tag{17}
\]

The first inclusion follows from holomorphy and \(A_0(\mathcal A_m)=K\), where \(\omega_U\) acts by zero on the vacuum. The second follows from its nonzero action on the permutation-twisted ground state:

\[
\Delta_m=n\frac{m^2-1}{m}>0.
\tag{18}
\]

Thus even a neutral magnetic relation need not be a permutation-twisted tensor relation.

There is a version that retains the original selected higher block. Let \(*_h\) denote the actual higher-Zhu product on \(\mathcal A_m\), with its integer-binomial formula. Form the state

\[
R_h=\mathop{*_{h}}_{j=0}^{h}(\omega_U-j\mathbf1),
\qquad
P_h(X)=\prod_{j=0}^{h}(X-j),
\tag{19}
\]

using a fixed left bracketing. Every factor and every intermediate state lies in the common neutral algebra \(U\). If a compatible integral model contains \(\omega_U\), the state (19) is integral before taking its generic relation class.

On every physical grade \(0\le j\le h\) of \(\mathcal A_m\), the zero mode of (19) is \(P_h(j)=0\). Holomorphy, rationality, and the faithful semisimple higher-Zhu action therefore imply

\[
R_h\in O_h(\mathcal A_m)\cap U.
\tag{20}
\]

This uses [Dong–Li–Mason, Theorems 4.9–4.10](https://arxiv.org/html/q-alg/9612010#S4): for a holomorphic rational VOA, the higher algebra is faithfully represented by its nonzero grades up to the specified level.

Now view the full permutation-twisted truncation corresponding to seed grades \(0\le r\le n\). Its physical conformal weight on \(V_r\) is

\[
\lambda_r
=\Delta_m+\frac rm
=h-\frac{n-r}{m}.
\tag{21}
\]

Since \(r<m\), each \(V_r\) is a bottom for its ordinary \(U\)-module sector: a positive-degree invariant mode would lower the seed grade by a positive multiple of \(m\). Hence the higher product in (19) acts on that bottom as the ordinary operator product, and

\[
\boxed{
o_g(R_h)|_{V_r}=P_h(\lambda_r)I,
\qquad
P_h(\lambda_n)=0,
\qquad
P_h(\lambda_0)\ne0.
}
\tag{22}
\]

More generally, if \(r<n\), then \(h-1<\lambda_r<h\), so no factor of \(P_h(\lambda_r)\) vanishes. The seed vacuum is present, making the last assertion in (22) unconditional. Therefore

\[
\boxed{
O_h(\mathcal A_m)\cap U
\not\subseteq O_{g,n/m}(T).
}
\tag{23}
\]

The state \(R_h\) kills the selected \(V_n\) block but survives on the lower seed block. This shows why annihilation of the magnetic truncation, even together with a generic magnetic circle expression, is insufficient for a full twisted-circle source witness. The new quartic charged remainder must be checked as its particular complete source; (23) does not decide that remainder.

Statements (17)–(23) concern generic relation spaces. No primitive mod-\(\pi\) obstruction is inferred: an integral circle expression for (20) can require a clearing scalar, and the surviving scalar in (22) can have positive prime valuation. The constructive normal form (9)–(15), in contrast, is integral and uses only the unit \(m\).
