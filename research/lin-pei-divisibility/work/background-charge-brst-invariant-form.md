# Invariant-form obstruction for the full BRST algebra

Status: proved; author readback and root's sole independent whole-proof review **PASS**. The note is frozen. This bounded result uses the frozen [BRST construction](background-charge-brst.md), [actual product and bracket](background-charge-brst-product.md), and [primary-gauge calculation](background-charge-brst-secondary.md). The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern its scope.

For the specified nonzero background charge and every \(n\ge2\), the full absolute ghost-one Lie algebra has no invariant bilinear form with central radical. This is independent of how its grading is labeled. Its actual critical space \(V_n\), and a separate noncentered copy, lie in the noncentral radical of every invariant form. Thus this full algebra cannot directly supply the usual symmetrizable Borcherds denominator construction.

## Convention and theorem

Let \(V\) be strongly rational and holomorphic of central charge \(24n\), with \(n\ge2\). Retain
\[
U=\mathbb Ze\oplus\mathbb Zf,\qquad e^2=f^2=0,\qquad(e,f)=1,
\qquad a=e+(n-1)f,\qquad\mathfrak h=U\otimes\mathbb C.
\tag{1}
\]
Write \(H^p_\lambda\) and \(R^p_\lambda\) for absolute and relative cohomology in actual ghost number \(p\). The Lian–Zuckerman bracket gives ordinary Lie algebras
\[
\mathfrak g=\bigoplus_{\lambda\in U}H^1_\lambda,
\qquad \mathfrak r=\bigoplus_{\lambda\in U}R^1_\lambda,
\qquad [\mathfrak g_\lambda,\mathfrak g_\mu]\subset\mathfrak g_{\lambda+\mu}.
\tag{2}
\]
The bracket is the actual residue operation on the tensor vertex algebra, and relative cohomology is bracket-closed; see [Lian–Zuckerman, equation (2.18) and Theorem 2.2](https://arxiv.org/html/hep-th/9211072#S2). No assignment of formal Fourier coefficients as root multiplicities is being made.

An invariant bilinear form here means a bilinear map \(B:\mathfrak g\times\mathfrak g\to\mathbb C\) satisfying
\[
B([z,x],y)+B(x,[z,y])=0.
\tag{3}
\]
Symmetry is not needed for the obstruction. A vector in its two-sided radical pairs to zero with every vector in either order.

**Theorem.** For every form satisfying (3),
\[
H^1_a\oplus H^1_{a+f}\subset\operatorname{rad}B,
\qquad H^1_a\cong H^1_{a+f}\cong V_n\ne0.
\tag{4}
\]
Every nonzero vector in this direct sum is noncentral. In particular, no invariant form on \(\mathfrak g\) is nondegenerate or has radical contained in the center. The same conclusion holds after forgetting or relabeling momentum, since (3) imposes no grading assumption.

## Proof from the actual bracket

The frozen endpoint calculation gives \(H^1_0=V_1\oplus\mathfrak h\). For every \(u\in\mathfrak h\), its \(\mathfrak h\) summand is represented by the closed field
\[
\chi_u=cu-(a,u)\partial c,
\qquad Q\chi_u=0,
\qquad b_{-1}\chi_u=u.
\tag{5}
\]
In particular, the map \(u\mapsto[\chi_u]\) is injective; these are cohomology classes, not merely formal auxiliary currents. The endpoint formulas prove closure including the required \(\partial c\) term.

For any absolute ghost-one representative \(x_\lambda\), the bracket convention and (5) give
\[
[\chi_u,x_\lambda]
=-\operatorname{Res}_zY(u,z)x_\lambda
=-(u,\lambda)x_\lambda.
\tag{6}
\]
The last equality holds on the whole momentum-\(\lambda\) chain space: the Heisenberg zero mode acts by \((u,\lambda)\), and acts trivially on \(V\) and the ghosts. Thus (6) also covers absolute representatives with \(c_0\) terms. It descends to cohomology because it was computed with the actual bracket.

Applying (3) with \(z=[\chi_u]\) yields
\[
(u,\lambda+\mu)B(x_\lambda,y_\mu)=0
\quad(u\in\mathfrak h).
\qquad
B(\mathfrak g_\lambda,\mathfrak g_\mu)=0\quad\text{if }\lambda+\mu\ne0.
\tag{7}
\]
Nondegeneracy of the hyperbolic form supplies the last implication. This orthogonality was forced by inner adjoint actions; it was not assumed as a property of \(B\).

At momentum \(\lambda\), the available oscillator level is
\[
N(\lambda)=n-\frac{(\lambda-a)^2}{2}.
\tag{8}
\]
If \(N(\lambda)<0\), the relative weight-zero complex is zero. The absolute one is also zero, since it is the sum of the relative chain space and its \(c_0\) copy. Cohomology at nonzero total weight contracts by \(b_0/L_0^{\mathrm{tot}}\).

At both \(\lambda=a\) and \(\lambda=a+f=e+nf\), the level is \(n\) and \(\lambda_e=1\). The first quartet coefficient is \(\lambda_e-(m+1)=-m\), nonzero for every \(m\ne0\). Hence the frozen quartet theorem gives \(R^1_\lambda\cong V_n\) and vanishing in other relative ghost degrees. Its absolute-to-relative exact sequence then gives \(H^1_\lambda\cong R^1_\lambda\). The opposite momenta satisfy
\[
N(-a)=4-3n<0,\qquad N(-a-f)=2-3n<0,
\qquad H^1_{-a}=H^1_{-a-f}=0.
\tag{9}
\]
Also \(V_n\ne0\): the Virasoro relation
\[
L_nL_{-n}\mathbf1=\frac{24n}{12}(n^3-n)\mathbf1\ne0
\tag{10}
\]
shows \(L_{-n}\mathbf1\ne0\) for \(n\ge2\). Equations (7)–(9), in either order of the arguments, put both nonzero sectors in the two-sided radical of every invariant form. Finally, \((f,a)=(f,a+f)=1\), so (6) gives \([\chi_f,x]=-x\) on their direct sum. No nonzero such vector is central. This proves the theorem. ∎

An invariant form with nondegenerate root-space pairing and at most central radical is part of the usual symmetrizable generalized Kac–Moody construction; [Borcherds, Section 3, properties (1)–(4) and Theorem 3.1](https://math.berkeley.edu/~reb/papers/gkma/gkma.pdf) make the central-kernel requirement explicit. The theorem prevents applying that construction to this unchanged full Lie algebra. A quotient only by a central ideal cannot fix it: pulling back a nondegenerate invariant form would have central radical, contradicting (4). Quotienting by an invariant-form radical instead kills the actual target \(H^1_a\cong V_n\).

## A bounded relative regrading obstruction

The preceding theorem is about the absolute algebra. The relative momentum-zero space is only \(V_1\oplus a^\perp\), so the absolute argument cannot simply be repeated with all \(\chi_u\). The relative physical pairing is perfect between momenta \(\lambda\) and \(2a-\lambda\), and restricts to a perfect symmetric pairing on \(P=R^1_a\cong V_n\).

Suppose an additive regrading \(\phi:U\to A\), with \(A\) torsion-free, makes this physical pairing homogeneous of degree zero. Its nonzero restriction to \(P\times P\) forces \(2\phi(a)=0\), hence \(\phi(a)=0\). Every \(x\in P\) would therefore be in degree zero. Its adjoint action on \(\mathfrak r\) is locally nilpotent, because
\[
(\operatorname{ad}x)^kR^1_\lambda\subset R^1_{\lambda+ka},
\qquad
N(\lambda+ka)=n-\frac{(\lambda+(k-1)a)^2}{2}\longrightarrow-\infty.
\tag{11}
\]
Here \(a^2=2(n-1)>0\). Each vector of the direct sum has finite momentum support, so (11) proves local nilpotence on the entire algebra.

This adjoint action is nonzero for every nonzero \(x\in P\). Indeed, \(E=ce^{-f}\) is a relative physical class: \(h_a(-f)=1\). The complete primary gauge from the frozen secondary calculation writes every class in \(P\) as \(cX\), where \(X\) uses only \(V\) and negative \(f\)-oscillators at momentum \(a\). That gauge proof does not use the secondary calculation's assumption \(V_1=0\). At \(a-f\), the same gauge and its restricted differential apply: the positive Virasoro action depends on \(\lambda_e=1\), and both levels are \(n\). The operator \(Y(e^{-f},z)\) has a simple leading pole on this gauge, since \((-f,a)=-1\), and its positive modes commute with the \(f\)-oscillators. Taking the residue preserves the entire transverse polynomial, up to a nonzero lattice cocycle scalar. Thus
\[
[E,cX]=-c(e^{-f})_0X,
\qquad \operatorname{ad}E:P\xrightarrow{\sim}R^1_{a-f}.
\tag{12}
\]
The identical finite gauge complexes make the second map an isomorphism on cohomology, not only on representatives.

A nonzero locally nilpotent adjoint action cannot also be diagonalizable. Therefore this regraded degree-zero space cannot be an ad-diagonalizable Cartan subalgebra. This excludes the specified additive repair of the physical pairing; it makes no claim about every invariant form or every possible Cartan of the relative algebra.

## Scope and check

The result uses the actual cohomological Lie bracket and its field residue, not just the Virasoro Euler characteristic or a Borcherds lift of an arbitrary integral modular function. It is a structural obstruction before denominator or Weyl-vector integrality can be invoked for this full algebra. It does not prove or disprove \(12\mid n\dim V_n\), and it does not exclude a different subalgebra, a larger construction with additional sectors, a different pairing or bracket, or another denominator argument. The separate \(n=1\), \(a=0\) construction is outside the stated range.

The author read the entire saved proof and checked the absolute endpoint class, extension of its bracket to all absolute representatives, the quartet hypotheses, both negative-level computations, positivity of \(\dim V_n\), the absence of a grading assumption on \(B\), and the relative gauge shift and local-nilpotence argument: **PASS**. One helper checked these bounded mechanisms.

Root completed the sole independent whole-proof review of all twelve displays, including the absolute endpoint classes and \(c_0\) representatives, both absent opposite sectors, the obstruction for arbitrary invariant forms, and the complete relative primary gauge and its momentum shift: **PASS**. The local-nilpotence argument and its bounded Cartan conclusion also passed. No correction remains. The note is frozen.
