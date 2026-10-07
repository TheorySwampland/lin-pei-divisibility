# Odd holonomy sigma gate

Status: bounded construction gate complete and frozen after complete author readback and the research lead's sole independent whole-proof review both passed. The pair decomposition is exact. The proposed separate fixed-block sigma construction fails, while a coupled translated construction remains open.

## Scope

Put \(N=24n\), \(B=V_{D_N^+}\), and
\[
R=L_{K(2)}\mathrm{TMF}_{(2)},\qquad
\operatorname{Semispin}(2N)=\operatorname{Spin}(2N)/\langle\omega\rangle.
\tag{1}
\]
The [two-primary inner theorem](two-primary-inner-character.md) constructs a class in \(\pi_{-48n}R\) with character \(\Delta^{-2n}Z_W\) for supplied finite-two-group magnetic orbifolds. The [mixed-order boundary](mixed-order-sigma-trace-boundary.md) proves that the same direct Borel trace misses odd and mixed-order holonomies. This note tests a different possible construction: retain each odd commuting pair, and trace a translated class over the two-primary parts in its centralizer.

No class realizing those translated functions is constructed below. In particular the local obstructions do not prove that every coupled construction fails.

## Pair decomposition

Let \(H\) be any finite group and \(F(g,h)\) a simultaneously conjugation-invariant scalar function on commuting pairs. Every finite-order element has a unique commuting odd-order part and two-power-order part, both powers of that element. Consequently every commuting pair has a unique decomposition
\[
g=ax,\qquad h=by,
\qquad a,b\text{ odd-order},\quad x,y\text{ two-elements},
\qquad [a,b]=[a,x]=[a,y]=[b,x]=[b,y]=[x,y]=1.
\tag{2}
\]
Conversely these data give a commuting pair. Fix an ordered odd commuting pair \((a,b)\) and put \(C=C_H(a,b)\). Its simultaneous conjugacy orbit has size \(|H|/|C|\). Therefore
\[
\boxed{
\frac1{|H|}\sum_{gh=hg}F(g,h)
=
\sum_{[(a,b)]_H}\frac1{|C_H(a,b)|}
\sum_{\substack{x,y\in C_H(a,b)\\
x,y\text{ two-elements}\\xy=yx}}F(ax,by).
}
\tag{3}
\]
The outer index includes identities and consists of ordered pairs, not subgroups or bases modulo a change of generators. There is no additional odd-order factor.

Equation (3) requires no anomaly hypothesis. To apply it to an actual magnetic character, assume the supplied actual extension \(W_t\), its full coherent anomaly trivialization \(t\), and the resulting scalar conjugation-invariant traces \(T_t(g,h)\). Then the [actual projection formula](finite-group-elliptic-congruence.md#integral-trace-and-exact-covariance) identifies the left side with \(Z_{W_t}\). Existence of this \(t\) includes vanishing of the full anomaly on the magnetic group \(H\); a two-local nullhomotopy alone is not a substitute. The counting identity itself neither needs nor proves that vanishing.

## Spin lift and conditional shifted formula

Suppose \(H\leq\operatorname{Semispin}(2N)\), and let \(\widetilde H\) be its full inverse image. Each odd element has a unique odd-order lift: of the two lifts exactly one has odd order. Write \(A,B\) for the odd lifts of \(a,b\). A lift of an element centralizing \(a\) has commutator with \(A\) in \(\langle\omega\rangle\). That commutator has order dividing the odd order of \(A\), and is therefore trivial. Thus
\[
[A,B]=1,\qquad
\widetilde C:=C_{\widetilde H}(A,B)=\pi^{-1}C_H(a,b),
\qquad |\widetilde C|=2|C_H(a,b)|.
\tag{4}
\]
In particular \(A,B\) are central in \(\widetilde C\). Unique odd lifting also identifies upstairs and downstairs odd-pair conjugacy orbits.

Every lift of a two-element is a two-element. A commuting pair \(x,y\in C\) has four lift pairs \((X\omega^\epsilon,Y\omega^\delta)\); all four have the same commutator. Moreover \([AX,BY]=[X,Y]\). Hence all four commute or none do.

Let \(\mathcal S_{A,B}(X,Y)\) denote the toral fermion expression at the combined holonomies \(AX,BY\), with specified line trivialization. This notation does not declare it to be an HKR character of an integral class. Assume its trivialization retains the actual magnetic \(t\) and the quotient descent of the [four-lift comparison](semispin-four-lift-comparison.md), so that
\[
\sum_{\epsilon,\delta\in\{0,1\}}
\mathcal S_{A,B}(X\omega^\epsilon,Y\omega^\delta)
=2\eta^{-2N}T_t(ax,by).
\tag{5}
\]
The logarithm transports and four theta identities in that proof are identities at arbitrary logarithms. Its [toral carry input](toral-lattice-carry-comparison.md) already permits every finite toral subgroup. These facts preserve the local calculation; they do not supply the missing global translated cohomology class or a mixed-group comparison of specified trivializations.

The [nonliftable-trace theorem](semispin-omitted-holonomy.md) applies to all commuting finite-order Semispin pairs, without an anomaly-vanishing hypothesis. Applying it to the omitted pairs, then (3)–(5), gives the conditional exact formula
\[
\boxed{
\Delta^{-2n}Z_{W_t}
=
\sum_{[(a,b)]_H}
\frac1{2|C_H(a,b)|}
\sum_{\substack{X,Y\in\widetilde C\\
X,Y\text{ two-elements}\\XY=YX}}
\mathcal S_{A,B}(X,Y).
}
\tag{6}
\]
Here \(\eta^{-2N}=\Delta^{-2n}\). The coefficient of each block is exactly its height-two trace normalization \(1/|\widetilde C|\). Finite addition introduces no extra denominator. Formula (6) says that the desired bookkeeping fits a sum of centralizer traces, conditional on integral realizations of the shifted functions.

## Fixed-block obstruction

There is an actual faithful cyclic inner action in the required dimension for which total String does not imply that the odd-fixed block is Spin. Let \(s\) generate \(C_6\), let \(L(s)=e^{2\pi i/6}\), and take
\[
W=L^5\oplus L^5\oplus L^5\oplus L^3\oplus\mathbf1^{N-4}.
\tag{7}
\]
The determinant of this actual unitary representation is \(L^{18}=1\). Give it that determinant trivialization, so it maps through \(SU(N)\) and has the induced Spin lift. Its vector action has order six since the weight-five character is faithful. Its Spin image also has order six: it is the image of this \(C_6\)-homomorphism and its vector image already has order six.

Every element acts trivially on the last \(N-4>0\) complex planes, whereas the vector action of \(\omega\) is \(-I\). Thus the Spin subgroup does not contain \(\omega\), and its image in Semispin is again a faithful \(C_6\). The [actual Semispin action on \(B\)](semispin-full-automorphism.md#full-automorphism-group) has kernel precisely \(\langle\omega\rangle\) upstairs. Equation (7) therefore gives a faithful actual order-six inner action on \(B\), not merely an abstract real representation.

Let \(t=c_1(L)\), so \(H^*(BC_6;\mathbb Z)=\mathbb Z[t]/(6t)\) in positive even degrees. The integral Chern calculation is
\[
c_1(W)=18t=0,\qquad
c_2(W)=\frac{18^2-(3\cdot25+9)}2\,t^2
=120t^2=0.
\tag{8}
\]
For the SU-induced Spin structure, \(\lambda(W_{\mathbb R})=-c_2(W)\), so a String structure exists on this actual \(C_6\)-representation.

The subgroup \(\langle s^2\rangle=C_3\) acts nontrivially on the first three lines and trivially on \(L^3\). Its fixed real block is
\[
V_0=L^3_{\mathbb R}\oplus\mathbf1^{2N-8},
\qquad
w_2(V_0)=3t\bmod2\ne0.
\tag{9}
\]
Nonvanishing is also detected by restriction to \(\langle s^3\rangle=C_2\), where \(L^3\) is the complex sign line. This disproves the separate fixed-block Spin premise. No actual orbifold extension for this example is asserted or needed for that orientation counterexample.

The determinant correction retains a nontrivial String coupling. In general write \(\rho=V_0\oplus M_{\mathbb R}\) and \(D=\det M\). The total Spin structure and the canonical complex structure on \(M\) induce a Spin\(^c\) structure on \(V_0\) with determinant \(D^{-1}\). Equivalently, there is a compatible stable Spin decomposition
\[
\rho=(V_0\oplus D_{\mathbb R})\oplus(M-D)_{\mathbb R},
\qquad
\lambda(V_0\oplus D_{\mathbb R})=c_2(M),\qquad
\lambda((M-D)_{\mathbb R})=-c_2(M)
\tag{10}
\]
when the specified total \(\lambda\) is zero. The virtual complex bundle \(M-D\) has its determinant trivialization and \(c_2(M-D)=c_2(M)\); additivity of the integral Spin class proves (10), without dividing a torsion class by two.

For (7), \(M=3L^5\), \(D=L^{15}\), and
\[
c_2(M)=75t^2=3t^2\ne0\quad\text{in }H^4(BC_6;\mathbb Z).
\tag{11}
\]
The two summands in (10) are Spin but not individually String. The specified total String structure trivializes their sum, not either summand.

Over a complex-oriented even-periodic \(E\), there is a partial repair: cancel the complex Thom class of \(M\) from the actual total sigma Thom class using the Thom isomorphism. This induces an integral \(E\)-orientation of \(V_0\), despite (9). It divides an invertible Thom orientation, never a zero Euler value. It does not identify that induced orientation with a separate fixed-block sigma class or with the desired translated expression.

## Odd torsion and Jacobi normalization

Let \(C\) be the elliptic curve of the height-two Morava theory \(E\). For odd \(d\), multiplication by \(d\) is an automorphism of its formal group: its linear coefficient is a unit. Thus there is no nonzero odd torsion in the formal group at zero. After a finite étale base extension defining a nonzero \(P\in C[d]\), translation takes \(\widehat C_0\) to \(\widehat C_P\), and
\[
T_P^*\mathcal I_C(0)=\mathcal I_C(-P).
\tag{12}
\]
The translated divisor is disjoint from the formal neighborhood of zero, so its ideal inclusion there is an isomorphism. This permits local integral units; it does not identify the translated global Thom line with the original one.

There is a genuine integral input: [Ando–French–Ganter, Theorem 7.3](https://arxiv.org/html/math/0605554#S7) constructs the canonical Jacobi orientation \(MSU\to E\mathcal J_C\), where \(\mathcal J_C=\Gamma(C\setminus0,\mathcal O)\). Evaluating at such a \(P\) gives an orientation over the corresponding coefficient extension. In a derivative-normalized local sigma frame, its positive-line Euler coordinate is
\[
e_{J,P}(x)=\frac{\sigma(x)\sigma(P)}{\sigma(x+P)},
\qquad
\frac{e_\sigma(x)}{e_{J,P}(x)}
=\frac{\sigma(x+P)}{\sigma(P)}.
\tag{13}
\]
The formula follows from [equation (6.2) and the sharp construction](https://arxiv.org/html/math/0605554#S6). A one-root formula uses local choices; its exponential rigidification cancels on determinant-trivial bundles. The canonical theorem is an \(SU\)-orientation, and individual moving eigenbundles need not be \(SU\).

Here \(e_\sigma(x)=\sigma(x)\) denotes the local factor, not a claimed integral \(MU\) sigma orientation. The first expression in (13) vanishes at zero; the target \(\sigma(x+P)\) does not. On bundles carrying the indicated orientations, the ratio is taken at Thom level, retaining its meaning through zero Euler values. Restoring \(\sigma(P)\) requires its coefficient theta line and Hodge degree. Dropping that factor or independently trivializing the block anomalies does not prove the desired character.

## Spectral descent obstruction

Even an integral construction over an odd-level elliptic base, invariant after summing the odd-pair labels, would not by itself give a class in \(\pi_{-48n}R\). The [frozen coefficient theorem](tmf-k2-character-obstruction.md#coefficient-image) identifies \(R\simeq E_2^{hG_{48}}\) and proves
\[
\operatorname{im}\phi_2
=
\Delta^{-2n}
\left(2^{\max(0,\,2-v_2(n))}\mathbb Z_2
+j\mathbb Z_2[[j]]\right).
\tag{14}
\]
For \(n=1\), the invariant integral Morava-\(E\) element \(\Delta^{-2}\) therefore has no lift to \(R\): its constant coefficient is one rather than a multiple of four. This is an exact counterexample to the implication “integral invariant coefficient implies TMF class,” not a claim about the desired orbifold sum.

An odd level need not have odd covering degree; already \(|GL_2(\mathbb F_3)|=48\). An invariant homotopy element is only a filtration-zero candidate in the homotopy-fixed-point spectral sequence. Coherent spectral descent, or a proof that the candidate survives, is still needed. Finite orbit sums avoid division by the covering degree, but do not remove its descent differentials. The full degree \(-48n\), equivalently modular weight \(-24n\), must also be retained; a freely chosen Morava-\(E\) periodicity unit need not descend.

## Remaining construction

A positive completion would construct coupled classes
\[
z_{A,B}\in E_{\mathrm{odd\ level}}^{48n}(B\widetilde C),
\qquad
\chi_2(z_{A,B})(X,Y)=\mathcal S_{A,B}(X,Y),
\tag{15}
\]
with the actual magnetic and String trivializations, the moving coefficient lines, and the determinant coupling retained. Their centralizer traces must then have coherent spectral descent whose total lies in \(\pi_{-48n}R\). Formula (6) would identify its character with \(\Delta^{-2n}Z_{W_t}\).

The exact pair decomposition, the local possibility of integral translated units, and the Jacobi orientation make this a distinct potential mechanism. Equations (9)–(11) invalidate the separate fixed-block argument, and (14) invalidates automatic descent from invariant coefficients. Neither establishes a global no-go for (15). Equality of anomaly classes alone supplies none of the missing specified line comparisons.

## Review

Complete author readback and the research lead's sole independent whole-proof review both passed the entire saved note and all fifteen numbered displays, including the distinction between counting and anomaly hypotheses, odd Spin lifting and trace normalization, actual order-six action and faithfulness, integral Spin/String and determinant calculations, the qualified Thom-cancellation repair, Jacobi normalization, and the exact spectral descent obstruction. The author and reviewer directly checked the primary Jacobi theorem and equation (6.2), including the positive-line Euler reciprocal and the local and special-unitary qualifications. No correction was required. Bounded supporting calculations checked the pair decomposition and lift multiplicities, the fixed-block example and determinant coupling, and the Jacobi normalization. They were not whole-proof reviews. The author read back the final metadata changes. This note is frozen; the coupled translated construction remains open. No canonical result or repository index is changed here.
