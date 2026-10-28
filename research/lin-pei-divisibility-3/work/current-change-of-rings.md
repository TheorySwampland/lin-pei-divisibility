# Derived change of rings for the actual current quotient

Let \(A\) be the commutative coefficient ring, and suppose the actual full-Hasse current construction gives a surjection of \(A\)-Lie algebras

\[
\mathfrak g\twoheadrightarrow\mathfrak h,
\qquad
\mathfrak k=\ker(\mathfrak g\to\mathfrak h).
\]

In the intended application these are the currents of \(S/p\) and \(B_M\). The Lie kernel need not be central. Put

\[
U=U_A(\mathfrak g),\qquad
V=U_A(\mathfrak h),\qquad
J=\ker(U\to V).
\tag{1}
\]

Let \(B\) be the actual left \(V\)-module, and let \(A\) be the trivial right module through the enveloping augmentations. No \(A\)-flatness of the current Lie algebras, their enveloping algebras, or \(B\) is assumed.

There is a canonical comparison

\[
A\otimes_U^{\mathbf L}B
\longrightarrow
A\otimes_V^{\mathbf L}B.
\tag{2}
\]

Its degree-zero map is the literal identity of ordinary coinvariants. Its complete higher correction is the derived bimodule described below. In particular, surjectivity of the current map does not make (2) a quasi-isomorphism.

The formulas are author derivations from standard derived tensor identities, awaiting independent review. For free differential graded resolutions and composition of derived tensor products, see the [Stacks Project, Differential Graded Algebra, Sections 22.33–22.38](https://stacks.math.columbia.edu/tag/09JD).

## The enveloping ideal

The surjection of Lie algebras induces a surjection \(U\to V\), and

\[
J=U\,\operatorname{im}(\mathfrak k\to U)\,U.
\tag{3}
\]

This follows directly from the universal property of the enveloping algebra. It does not require an injective map \(\mathfrak g\to U\), a PBW basis, or flatness.

The conormal module \(J/J^2\) is a \(V\)-bimodule. There is a surjection

\[
V\otimes_A\mathfrak k\otimes_AV
\twoheadrightarrow J/J^2,
\tag{4}
\]

but it is not identified with \(\mathfrak k\), its abelianization, or a central module. Both \(V\)-actions and all relations inherited from the actual enveloping ideal remain.

## Canonical correction triangle

Use cohomological grading, so
\[
H^{-i}(M\otimes_U^{\mathbf L}N)=\operatorname{Tor}_i^U(M,N).
\]

Form the derived \(V\)-bimodule

\[
\mathcal C=V\otimes_U^{\mathbf L}V
\]

and its multiplication counit
\[
\mu:\mathcal C\longrightarrow V.
\]

Let
\[
\mathcal E=\operatorname{Fib}(\mu).
\tag{5}
\]

The surjectivity \(U\to V\) gives \(V\otimes_UV=V\), hence

\[
H^0(\mathcal E)=0,\qquad
H^{-i}(\mathcal E)=\operatorname{Tor}_i^U(V,V)
\quad(i\ge1).
\tag{6}
\]

All bimodules and their actions are understood in the derived sense. If the base algebra is not flat, a resolved bimodule model is used as specified below; an ordinary tensor product of underived enveloping algebras is not substituted.

Derived associativity gives

\[
A\otimes_U^{\mathbf L}B
\simeq
A\otimes_V^{\mathbf L}
\mathcal C
\otimes_V^{\mathbf L}B.
\tag{7}
\]

Therefore (2) belongs to the exact triangle

\[
\boxed{
\mathcal T
\longrightarrow A\otimes_U^{\mathbf L}B
\longrightarrow A\otimes_V^{\mathbf L}B
\longrightarrow\mathcal T[1],
\qquad
\mathcal T=
A\otimes_V^{\mathbf L}\mathcal E\otimes_V^{\mathbf L}B.
}
\tag{8}
\]

This is the complete correction. It includes all higher Tor, rather than only the ordinary Lie kernel.

Since \(\mathcal E\) is concentrated in cohomological degrees at most \(-1\), the same is true of \(\mathcal T\). It follows that

\[
\boxed{
H^0(A\otimes_U^{\mathbf L}B)
=A\otimes_UB
=A\otimes_VB
=H^0(A\otimes_V^{\mathbf L}B).
}
\tag{9}
\]

The equality in the middle also follows directly because the action on \(B\) already factors through \(V\). The comparison preserves every actual ordinary coinvariant class, including any selected vacuum class.

For the fixed modules \(A,B\), comparison (2) is a quasi-isomorphism precisely when \(\mathcal T\) is acyclic. A stronger sufficient condition, uniform in all modules, is \(\mathcal C\simeq V\), equivalently \(\operatorname{Tor}_i^U(V,V)=0\) for all \(i>0\). No such vanishing follows from the given surjection.

## The first two relation layers

The short exact sequence \(0\to J\to U\to V\to0\), used in both arguments of Tor, gives the exact bimodule formulas

\[
\boxed{
\operatorname{Tor}_i^U(V,V)\cong
\begin{cases}
V,&i=0,\\
J/J^2,&i=1,\\
\ker\!\left(J\otimes_UJ\xrightarrow{\mathrm{mult}}J\right),&i=2,\\
\operatorname{Tor}_{i-2}^U(J,J),&i\ge3.
\end{cases}
}
\tag{10}
\]

For example, tensoring \(0\to J\to U\to V\to0\) by \(V\) identifies the first Tor with \(V\otimes_UJ=J/J^2\), since the following map \(V\to V\) is the identity. In degree two, the two long exact sequences identify the Tor with the kernel of the actual multiplication \(J\otimes_UJ\to J\). Higher degrees shift twice because \(U\) is free over itself. No assertion about freeness over the coefficient ring is needed.

The first nonzero cohomology of the correction in (8) is

\[
\boxed{
H^{-1}(\mathcal T)
=A\otimes_V(J/J^2)\otimes_VB.
}
\tag{11}
\]

The long exact sequence of (8) therefore gives

\[
\boxed{
\begin{aligned}
\operatorname{Tor}_2^U(A,B)
&\longrightarrow\operatorname{Tor}_2^V(A,B)\\
&\longrightarrow
A\otimes_V(J/J^2)\otimes_VB\\
&\longrightarrow\operatorname{Tor}_1^U(A,B)
\longrightarrow\operatorname{Tor}_1^V(A,B)
\longrightarrow0.
\end{aligned}
}
\tag{12}
\]

In particular, the degree-one comparison is surjective, but its kernel can contain the conormal contribution (11), modulo the preceding transgression. The latter cannot be omitted.

If \(B=A\) is also trivial and \(I_U=\ker(U\to A)\), then \(J\subset I_U\), and (11) becomes

\[
J/(I_UJ+JI_U).
\tag{13}
\]

For a general coefficient module \(B\), one must retain its right tensor factor in (11). Replacing it by a scalar augmentation would change the correction.

## A bar model that does not assume base flatness

The naive relative bar expression
\[
V\otimes_AU^{\otimes_A s}\otimes_AV
\]
need not be a flat resolution over \(U\) when \(U\) and \(V\) are not \(A\)-flat. Its bare homology is therefore not asserted to compute \(\mathcal C\).

A valid explicit construction is as follows.

* Choose a nonpositive semi-free differential graded associative \(A\)-algebra \(P\) with a quasi-isomorphism \(P\to U\).
* Resolve the composite \(P\to V\) by a relative semi-free differential graded algebra \(P\to Q\) and a quasi-isomorphism \(Q\to V\).
* Compute
  \[
  \mathcal C\simeq
  \operatorname{Tot}\operatorname{Bar}_A(Q,P,Q).
  \tag{14}
  \]

The free algebra resolutions are obtained by adjoining degree-zero generators, degree-\(-1\) generators for relations, and successively lower generators for the remaining homology. Their underlying complexes are \(K\)-flat over \(A\), and the two-sided bar terms now give a legitimate derived tensor model. This construction resolves the algebras as they actually are; it does not replace them by symmetric algebras or discard coefficient torsion.

In bar length \(s\), the terms are \(Q\otimes_AP^{\otimes_A s}\otimes_AQ\), with the internal differential and the usual signed bar faces. On degree-zero inputs the bar boundary is explicitly

\[
\begin{aligned}
b(q_0|p_1|\cdots|p_s|q_{s+1})
={}&q_0p_1|p_2|\cdots|p_s|q_{s+1}\\
&+\sum_{i=1}^{s-1}(-1)^i
q_0|p_1|\cdots|p_ip_{i+1}|\cdots|p_s|q_{s+1}\\
&+(-1)^s q_0|p_1|\cdots|p_{s-1}|p_sq_{s+1}.
\end{aligned}
\tag{15}
\]

For homogeneous differential graded inputs, the internal differential and suspensions carry their ordinary Koszul signs. Multiplication gives the augmentation to \(Q\); its homotopy fiber computes (5). Resolving \(A\) and \(B\) as \(Q\)-modules before the two outer tensor products computes (8).

This also explains why a splitting of \(\mathcal C\) as a one-sided complex, if available, is insufficient: the correction uses both \(V\)-actions. No bimodule splitting
\(\mathcal C\simeq V\oplus\bigoplus_i\operatorname{Tor}_i^U(V,V)[i]\)
is assumed.

## Change-of-rings spectral sequence

The same comparison can be organized as the convergent first-quadrant spectral sequence

\[
\boxed{
E^2_{a,b}
=\operatorname{Tor}_a^V
\left(A,\operatorname{Tor}_b^U(V,B)\right)
\Longrightarrow
\operatorname{Tor}_{a+b}^U(A,B).
}
\tag{16}
\]

Here
\[
\operatorname{Tor}_0^U(V,B)=B,
\qquad
\operatorname{Tor}_1^U(V,B)
=(J/J^2)\otimes_VB.
\tag{17}
\]

The five-term sequence is exactly (12). One may construct (16) using free module resolutions over the actual rings, independently of the resolved algebra bar model. This is the noncommutative change-of-rings version of the standard Tor spectral-sequence construction; compare the [Stacks Project, Section 15.62](https://stacks.math.columbia.edu/tag/061Y).

## Scope for the current application

Once the actual Hasse-current map and the factorization of the \(B_M\)-action have been supplied, equations (8)–(17) are formal consequences of that specific surjection. They retain the full noncentral relation ideal and all higher correction.

The comparison alone gives no new annihilation of the selected ordinary vacuum class: equation (9) identifies it unchanged. A derived evaluation involving higher source classes must retain the correction triangle and any comparison homotopies used with the actual evaluator. The arithmetic content lies in that additional actual evaluation or boundary identity, rather than in replacing the full current envelope by its quotient.
