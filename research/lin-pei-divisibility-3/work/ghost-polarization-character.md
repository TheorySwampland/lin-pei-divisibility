# Ghost polarization and the flavored Koszul character

Research date: 2026-10-28. The entry was reread in full. This calculation concerns finite changes of the ghost Fock polarization in the hidden \(N=2\) construction, with no assumption of a global spectral-flow action. It gives explicit polynomial and support contractions, identifies their charge shifts, and shows what finite picture changes can and cannot do to the meromorphic character.

The main conclusion is that a finite polarization change multiplies the meromorphic continuation by a nonzero Laurent monomial and a sign. Compact support gives the same pole divisor. A finite combination that cancels all nonidentity zero-mode torsion poles necessarily changes the quartet Euler multiplicity. The pole-free BRST cohomology still exists, but its flavored trace is not the raw ghost trace: the BRST differential has \(J_0\)-charge one.

## The actual charge assignment

Use the Koszul quartet in [Figueroa-O'Farrill, arXiv:hep-th/9507145v1, equations (3.3) and (4.2)](https://arxiv.org/pdf/hep-th/9507145v1), with \(\lambda=2-n\), as recorded in [ghost-supersymmetric-index.md](ghost-supersymmetric-index.md#a-hidden-n2-algebra-with-the-desired-formal-index). The new quartet is \((b,c;\beta,\gamma)\); the original string ghosts are \((\widetilde b,\widetilde c)\).

\[
\begin{array}{c|rrrrrr}
\text{field}&b&c&\beta&\gamma&\widetilde b&\widetilde c\\ \hline
J_0\text{-charge}&n&-n&n-1&1-n&-1&1
\end{array}
\tag{1}
\]

The quartet differential is \(d_{\mathrm K}=\operatorname{Res}(b\gamma)\). Harmless overall signs can be absorbed in the paired generators, giving

\[
d_{\mathrm K}c=\gamma,\qquad
d_{\mathrm K}\beta=b,\qquad
d_{\mathrm K}b=d_{\mathrm K}\gamma=0.
\tag{2}
\]

Consequently

\[
[J_0,d_{\mathrm K}]=d_{\mathrm K}.
\tag{3}
\]

The original BRST differential has the same charge. Thus \(y^{J_0}\) is not an endomorphism of the BRST complex commuting with its differential. An odd acyclic pair in charges \(j,j+1\) contributes
\(y^j-y^{j+1}=(1-y)y^j\) to the flavored supertrace, although its cohomology is zero. Quartet contraction preserves the unflavored Euler index; it does not preserve the full \(y\)-dependent chain trace.

## Polynomial zero-mode complex

Normalize the zero-mode differential to

\[
K_+=\mathbb C[x]\otimes\Lambda(\theta),\qquad
d=x\partial_\theta,
\tag{4}
\]

where \(x=\gamma_0\), \(\theta=c_0\), and

\[
\operatorname{charge}(x)=a=1-n,\qquad
\operatorname{charge}(\theta)=b=-n=a-1.
\tag{5}
\]

The even polynomial part has cohomological degree zero and the odd \(\theta\)-part has degree \(-1\). The differential raises both cohomological degree and \(J_0\)-charge by one. Its cohomology is one even class represented by \(1\), of charge zero.

This has explicit maps. Let \(p_+(f+\theta g)=f(0)\), \(i_+(1)=1\), and

\[
h_+(f)=\theta\,\frac{f-f(0)}x,\qquad
h_+(\theta g)=0.
\tag{6}
\]

Then \(dh_++h_+d=1-i_+p_+\). The homotopy lowers \(J_0\)-charge by one; the inclusion and projection preserve it.

For \(a\ne0\), the chain character in its polynomial convergence region is

\[
\chi_+(y)
=\frac{1-y^b}{1-y^a}
=\frac{1-y^{-n}}{1-y^{1-n}}.
\tag{7}
\]

The cohomology character is \(1\). For \(n>1\), the meromorphic limit of (7) as \(y\to1\) is \(n/(n-1)\), rather than the cohomology Euler value \(1\). Equations (3) and (6) explain the difference: this limit of a rational flavored trace is not the unflavored Euler characteristic of the contracted complex.

When \(n=1\), \(x\) has charge zero and the flavored zero-mode trace has infinite multiplicity in one charge; no choice of \(y\) regularizes it. When \(n=2\), (7) reduces to \(1+y^{-1}\), still different from the cohomology character. When \(n\ge3\), it has genuine nonidentity torsion poles.

## Support and opposite polarization

The algebraic support module at the origin is

\[
M=H^1_{(x)}(\mathbb C[x])
=\mathbb C[x,x^{-1}]/\mathbb C[x]
=\operatorname{span}\{x^{-1},x^{-2},\ldots\}.
\tag{8}
\]

This is the opposite Weyl polarization: differentiation acts on the principal parts, and the generator \(x^{-1}\) plays the role of a delta vacuum. Set

\[
K_- =M\otimes\Lambda(\theta),\qquad d=x\partial_\theta.
\tag{9}
\]

Its cohomology is a single odd class

\[
v_-=\theta x^{-1},\qquad
\operatorname{charge}(v_-)=b-a=-1.
\tag{10}
\]

Indeed multiplication by \(x\) is surjective on \(M\), with kernel \(\mathbb Cx^{-1}\). Explicitly,

\[
p_-(f+\theta g)=[x^{-1}]g,\qquad
i_-(1)=\theta x^{-1},\qquad
h_-(f)=\theta x^{-1}f,\quad h_-(\theta g)=0.
\tag{11}
\]

Multiplication in (11) uses the unique strictly negative Laurent representative of \(f\). These maps obey \(dh_-+h_-d=1-i_-p_-\).

In the opposite convergence region,

\[
\operatorname{ch}M
=\frac{y^{-a}}{1-y^{-a}}
=-\frac1{1-y^a},
\qquad
\chi_-(y)=-\chi_+(y)
\tag{12}
\]

as meromorphic functions. Compact support has not removed the pole.

To make the support cohomology again one even class of charge zero, one must reverse parity and tensor with a line of charge \(+1\). At the level of graded complexes this gives

\[
\widehat K_-=\Pi K_-\otimes\mathbb C_{+1},
\qquad
\operatorname{sch}\widehat K_-(y)=y\,\chi_+(y).
\tag{13}
\]

The normalized support complex and \(K_+\) have explicit quasi-isomorphisms through their common one-dimensional cohomology, using (6) and (11). Their chain characters still differ by the displayed monomial. Whether this charge shift extends to a module of the full \(N=2\) algebra is additional structure; it is not supplied by the zero-mode calculation.

For the conjugate differential \(d=\theta\partial_x\), with \(\operatorname{charge}\theta=\operatorname{charge}x+1\), the same calculation gives polynomial cohomology \(1\) and support cohomology \(\theta/x\) of charge \(+1\). Normalizing its parity and charge instead multiplies the meromorphic chain character by \(y^{-1}\).

## Finite Fock picture change

An admissible finite polarization change here means that finitely many commuting Weyl oscillator pairs are exchanged between creation and annihilation, with the corresponding fermionic Clifford polarizations and vacuum weights retained. It includes the usual finite picture shifts of the free ghost Fock modules. It does not include an infinite picture sum, a relaxed Weyl module, or a new completion of the state space.

Let \(X=q^E y^a\) be a commuting oscillator weight and \(Y=q^{E'}y^b\) a fermionic oscillator weight. The local character identities are

\[
\frac1{1-X^{-1}}=-\frac{X}{1-X},
\qquad
1-Y^{-1}=-Y^{-1}(1-Y).
\tag{14}
\]

The vacuum itself contributes another nonzero Laurent monomial and possibly a parity sign. Applying (14) to each changed oscillator proves:

**Proposition.** Any single finite Fock polarization change alters the meromorphic continuation of the character by

\[
\varepsilon q^A y^B,\qquad\varepsilon\in\{1,-1\},
\tag{15}
\]

with the exponents in the corresponding weight lattice. In particular it cannot change the meromorphic pole divisor.

This is a direct oscillator statement; it does not assume a spectral-flow symmetry of the full VOA or a Jacobi transformation law. A matched change preserving the quartet cohomology requires tracking the shifts illustrated in (10)–(13), rather than declaring all picture vacua to have the same charge.

There is also an important distinction between continuation and trace. The two series

\[
\sum_{r\ge0}X^r,\qquad
\sum_{r\ge1}X^{-r}
\tag{16}
\]

converge in disjoint regions. Their meromorphic continuations sum to zero, while their formal sum is the bilateral delta series \(\sum_{r\in\mathbb Z}X^r\). Thus a cancellation between opposite pictures does not itself construct an ordinary convergent trace on their direct sum. A common trace domain or a specified distributional prescription is required.

## Finite combination and its retained multiplicity

Finite signed sums or finite filtered complexes built from pictures can cancel individual residues. The preceding proposition does not prohibit that. There is, however, a precise zero-mode obstruction to canceling all nonidentity torsion poles while retaining one quartet Euler class.

Put \(k=n-1\ge2\) and

\[
S_k(y)=1+y+\cdots+y^{k-1}.
\]

The polynomial-polarization character is

\[
\chi_+(y)=y^{-1}\frac{S_{k+1}(y)}{S_k(y)}.
\tag{17}
\]

The numerator and denominator in (17) are coprime over \(\mathbb Z[y]\). Suppose a finite zero-mode picture combination has meromorphic character \(P(y)\chi_+(y)\), where \(P\in\mathbb Z[y,y^{-1}]\). With each picture's parity and cohomology shift retained, \(P(1)\) is the signed count of its one-class picture sectors, hence its unflavored quartet Euler multiplicity. It is not evaluation of the rational flavored trace: the latter has limit \(P(1)n/(n-1)\).

If every nonidentity \(k\)-th-root pole cancels, then

\[
S_k(y)\mid P(y)\quad\text{in }\mathbb Z[y,y^{-1}],
\qquad
k\mid P(1).
\tag{18}
\]

To prove this, cancellation requires \(P\) to vanish at every root of the squarefree monic polynomial \(S_k\), since \(S_{k+1}\) is nonzero there. Polynomial division after multiplying \(P\) by a power of \(y\) gives divisibility over \(\mathbb Z\), and evaluation at \(y=1\) gives (18).

In particular, a finite picture construction retaining Euler multiplicity \(1\) cannot cancel all these zero-mode poles. Multiplying by \(S_k\) would cancel them, but replaces the retained Euler coefficient \(D\) by \(kD\). This is a statement about finite picture combinations of this specified complex; arbitrary extensions or infinite completions outside that class remain separate possibilities.

The full elliptic pole divisor and its infinitely many translates are treated in the parent [relative ghost Jacobi calculation](relative-ghost-jacobi.md). Equation (18) is a separate local calculation retaining the exact cohomology multiplicity.

## What an Euler or Thom factor changes

Multiplication by \(1-y^a\) would remove the denominator in (7), but it has a concrete homological meaning. Let \(A=\mathbb C[x]\). Derived restriction of (4) to the origin is

\[
K_+\otimes_A^{\mathbf L}A/(x)
=\Lambda(\theta),\qquad d=0.
\tag{19}
\]

The complex \(K_+\) is free over \(A\), so this calculation needs no additional resolution. Its character is \(1-y^b=(1-y^a)\chi_+(y)\), and it has two cohomology classes instead of one. Its unflavored Euler multiplicity is zero. Thus this literal Euler-factor repair does not preserve the required index.

Support cohomology (8) is different from derived restriction (19). Support keeps one class with the parity and charge shift (10), but retains the meromorphic denominator. Derived restriction removes the denominator, but introduces the extra Tor class. Confusing these two operations would incorrectly remove both the pole and its cohomological cost.

## The original relative zero mode

The original \(\widetilde c_0\) is an exterior zero mode of \(J_0\)-charge one. Before relative extraction its chain character contributes \(1-y\). For \(n>1\), the meromorphic function (7) is finite at \(y=1\), as is every finite Laurent-monomial multiple or finite sum of such functions. The support modification (12)–(13) has the same property. These operations therefore cannot supply the compensating pole \(1/(1-y)\).

Adjoining an unpaired commuting zero mode of charge one does supply \(1/(1-y)\), but gives polynomial cohomology with infinitely many classes. Pairing it into an actual Koszul complex restores the corresponding numerator; imposing support or a Thom restriction incurs the costs above. Simply taking relative cohomology removes \(\widetilde c_0\), but changes the trace normalization and its elliptic law, as described in [the hidden \(N=2\) analysis](ghost-supersymmetric-index.md#relative-zero-mode-extraction-is-an-additional-issue).

Taking BRST cohomology before tracing is a legitimate way to retain \(D\) and eliminate the auxiliary complex. It does not preserve the raw flavored ghost trace, because of (3). In particular it does not establish that the resulting trace still has Jacobi index \(n\). A successful infinite or derived completion must provide that comparison, its trace domain, and its retained zero-mode normalization explicitly.
