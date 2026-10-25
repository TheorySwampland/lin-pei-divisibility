# Nodal character extension

Author derivation, 2026-10-25, continuing from commit 0049917. The [entry](../ENTRY.md) was reread in full. The rational nodal moment formula can be extended using \(F/S\)-valued polynomial characters, even when no single \(F\)-valued moment sequence represents the extension. This gives an exact sufficient criterion for an actual completed stress correction, with zero constant sewing coefficient and with representatives in the vacuum Virasoro summand. Allowing a first sewing coefficient gives a weaker kernel condition than fixing it to zero. The full \(H_I\) problem can have further solutions not covered by this polynomial-character construction.

The inputs are the [rational stress formula](stress-trace-two-jet.md), [projected lattice duality](stress-projection-glue.md), and [six-input stress criterion](simultaneous-virasoro-relation.md). This is a new extension construction, not an independent review or a divisibility-family calculation.

## The actual lattice and polynomial map

Retain the coefficient DVR \(S\), its fraction field \(F\), and the actual lattices

\[
A\subseteq L=L^\#\subseteq U=A^\#,\qquad
C=L\cap\nu^{-1}U,\qquad
H_I=(L+\nu I)/A.
\tag{1}
\]

Let \(\mathcal W\) be the characteristic-zero vacuum Virasoro summand and \(\pi\) its orthogonal projection. In this note use the positive direct sums

\[
\mathcal K=\bigl(\pi(A+C)\bigr)_{>0},
\qquad
\mathcal U=\bigl(\pi U\bigr)_{>0}.
\tag{2}
\]

They are actual graded \(S\)-lattices in \(\mathcal W_{>0}\), with finite free grades. No preservation of \(A,C,U\) by \(\pi\) is assumed. The established perfect grade-wise linking duality is

\[
\boxed{
(\mathcal U/\mathcal K)^\vee
=\frac{(L+\nu I)\cap\mathcal W}{A\cap\mathcal W}
}
\tag{3}
\]

in positive grade, where \(\vee=\operatorname{Hom}_S(-,F/S)\). The right side embeds in \(H_I\) and is exactly its submodule of classes admitting vacuum-Virasoro representatives.

Let

\[
\mathscr P=xF[x].
\]

On a positive state \(a\), write \(P(a)=P_a(x)\) for the universal highest-line polynomial, \(\mathcal F(a)(x)\) for the first-descendant trace polynomial, and \(\mathcal E(a)\) for the vacuum grade-two trace. Define

\[
\boxed{
D(a)=\mathcal F(a)-P(a)-P_a(1)\in\mathscr P,
\qquad
\alpha(a)=\nu\mathcal E(a)\pmod S.
}
\tag{4}
\]

The assertion \(D(a)\in xF[x]\) uses the exact identity
\(\mathcal F(a)(0)=P_a(1)\).
When including the vacuum, replace \(P\) by \(P_a-P_a(0)\), \(\mathcal E\) by \(\mathcal E-\mathcal P_0\), and the last term in \(D\) by \(P_a(1)-P_a(0)\). All three maps then vanish on the vacuum.

With the primal stress operators \(\mathsf A,\mathsf B,\mathsf P_1=L_1,\mathsf P_2\), the rational identities become

\[
\begin{aligned}
P\mathsf A=P\mathsf B&=0,&
D\mathsf A&=-P\mathsf P_1,&D\mathsf B&=0,\\
\mathcal E\mathsf A&=-2\mathcal P_0\mathsf P_2,&
\mathcal E\mathsf B&=-\mathcal P_0\mathsf P_2.
\end{aligned}
\tag{5}
\]

The maps also annihilate every supplied divided translation relation over \(F\). Each finite state is sent to a finite polynomial.

## A correction with zero first coefficient

First require \(h_0=h_1=0\). Put

\[
M=P(\mathcal K)\subseteq\mathscr P,\qquad
\mathcal K_0=\mathcal K\cap\ker P.
\tag{6}
\]

**Extension theorem.** There is an \(S\)-linear character
\(\chi:\mathscr P\to F/S\) such that

\[
\ell_2=\chi\circ P-\alpha
\tag{7}
\]

annihilates \(\mathcal K\) if and only if

\[
\boxed{\nu\mathcal E(\mathcal K_0)\subseteq S.}
\tag{8}
\]

For necessity, apply (7) to an element of \(\mathcal K_0\). Conversely, (8) makes

\[
P(k)\longmapsto\alpha(k),\qquad k\in\mathcal K,
\tag{9}
\]

a well-defined \(S\)-linear character of \(M\). The module \(F/S\) is divisible, hence injective over the DVR. Thus (9) extends to \(\mathscr P\).

The resulting \(\ell_2\), restricted to \(\mathcal U\), factors through \(\mathcal U/\mathcal K\). Equation (3) supplies a definite completed \(H_I\)-class \(h_2\) in every conformal grade. The identities (5) give

\[
\ell_2\mathsf A=2\varepsilon\mathsf P_2,
\qquad
\ell_2\mathsf B=\varepsilon\mathsf P_2,
\qquad \varepsilon=\nu\mathcal P_0,
\tag{10}
\]

and all divided translation equations. Consequently \(h(Q)=Q^2h_2\pmod{Q^3}\) is an actual all-input stress correction. Pullback along the projection map from the original carrier to \(\mathcal U/\mathcal K\) supplies the equations on every actual input in \(U\).

The character in this theorem need not be the reduction of an \(F\)-linear rational moment functional. That stronger conclusion is not used in obtaining the actual torsion correction.

## Allowing a first coefficient

There is an exact extension criterion retaining both polynomial-character freedoms. Define

\[
\mathcal K_1
=\{v\in\mathcal K:P(v)=0,\ D(v)\in M\}.
\tag{11}
\]

**Two-character theorem.** There exist \(S\)-linear characters
\(\chi_1,\chi_2:\mathscr P\to F/S\) for which

\[
\boxed{
\ell_1=\chi_1\circ P,\qquad
\ell_2=\chi_1\circ D+\chi_2\circ P-\alpha
}
\tag{12}
\]

both annihilate \(\mathcal K\) if and only if

\[
\boxed{\nu\mathcal E(\mathcal K_1)\subseteq S.}
\tag{13}
\]

For necessity, descent of \(\ell_1\) says that \(\chi_1(M)=0\). On \(v\in\mathcal K_1\), both polynomial terms in \(\ell_2(v)\) consequently vanish, giving (13).

For sufficiency, define a character on the submodule
\[
M+D(\mathcal K_0)\subseteq\mathscr P
\]
by
\[
m+D(v)\longmapsto\alpha(v),\qquad m\in M,\quad v\in\mathcal K_0.
\tag{14}
\]
It is well defined precisely because (13) kills a difference \(v-v'\) whose \(D\)-image lies in \(M\). Extend (14) to \(\chi_1\) on \(\mathscr P\), using injectivity. It vanishes on \(M\), so \(\ell_1\) descends.

Now the residual character
\[
k\longmapsto\alpha(k)-\chi_1(D(k))
\tag{15}
\]
on \(\mathcal K\) vanishes on \(\mathcal K_0\), by (14). It therefore defines a character on \(M=P(\mathcal K)\). Extend that character to \(\chi_2\) on \(\mathscr P\). This proves (12).

The resulting actual classes \(h_1,h_2\) are supplied grade by grade by (3), and their completed sequence satisfies

\[
\boxed{
\ell_1\mathsf A=\ell_1\mathsf B=0,\qquad
\ell_2\mathsf A+\ell_1\mathsf P_1=2\varepsilon\mathsf P_2,\qquad
\ell_2\mathsf B=\varepsilon\mathsf P_2.
}
\tag{16}
\]

All divided translation relations vanish as well. Thus (13) supplies an actual all-input solution of the six-input stress system with \(h_0=0\).

Because \(\mathcal K_1\subseteq\mathcal K_0\), allowing the first coefficient weakens the required condition. The first correction can absorb a source on \(v\in\mathcal K_0\) through the class of \(D(v)\) in \(\mathscr P/M\). It cannot do so when that class is already zero.

## An actual finite detector

The simultaneous character constraints can be expressed by one fixed map on the forbidden lattice:

\[
\begin{aligned}
J:\mathcal K\oplus\mathcal K&\longrightarrow\mathscr P\oplus\mathscr P,\\
J(u,v)&=(P(u)+D(v),P(v)),\\
\beta(u,v)&=\alpha(v).
\end{aligned}
\tag{17}
\]

Condition (13) is exactly \(\beta|_{\ker J}=0\). A failure therefore has the explicit finite witness

\[
\boxed{
u,v\in\mathcal K,\qquad
P(v)=0,\qquad P(u)+D(v)=0,\qquad
\nu\mathcal E(v)\notin S.
}
\tag{18}
\]

Both vectors have finite conformal support. They have actual preimages in \(A+C\) by the definition of \(\mathcal K\); no auxiliary lattice is substituted. Their polynomials and vacuum trace are computed by the finite formulas in the [trace note](stress-trace-two-jet.md).

This is a detector against the polynomial-character construction with \(h_0=0\). It is not automatically a nonzero-source kernel element for the unrestricted six-input map. An unrestricted nodal torsion functional can see classes in \(\ker P\) that disappear only after rationalization, and corrections in other Virasoro summands or with nonzero \(h_0\) remain available.

The positive direction has greater scope: once (13) is proved, the constructed classes really belong to the original \(H_I\) and solve every stress-current/input equation through \(Q^2\). It is not merely a compatibility test in the auxiliary Virasoro algebra.

## Finite feasibility implies a completed correction

Let \(\mathcal K_{\le B}\) be the sum of its actual grades through \(B\). It is finite free. Restrict (17) to this finite lattice, and let \(N_B\) be its image. The module \(N_B\) is a finitely generated torsion-free \(S\)-submodule of a finite-dimensional polynomial space, hence is free.

If \(\beta\) vanishes on the restricted kernel, it defines a character on \(N_B\). Choose an \(S\)-basis of \(N_B\), lift each character value from \(F/S\) to \(F\), and extend the resulting linear map over its \(F\)-span. Extending further to the finite polynomial ambient space gives two \(F\)-linear moment functionals satisfying every required congruence through that conformal bound.

Conversely, such rational moment functionals annihilate the restricted kernel. Every element of \(\ker J\) has finite conformal support. Therefore

\[
\boxed{
\begin{gathered}
\text{every finite actual conformal range admits rational moment congruences}\\
\Longleftrightarrow\quad
\beta|_{\ker J}=0\\
\Longleftrightarrow\quad
\text{the completed polynomial-character correction (12) exists.}
\end{gathered}
}
\tag{19}
\]

The rational solutions at different bounds need not themselves form a compatible \(F\)-valued sequence. Injectivity supplies the compatible torsion character directly. Equation (19) is an algebraic finite-feasibility principle over the actual lattice; it assumes neither a finite residue field nor completeness of \(S\).

The finite ranges in (19) concern all elements of \(\mathcal K_{\le B}\). Checking only a smaller auxiliary coordinate order, or only finitely many current/input probes, does not establish that premise.

## The completed moment interpretation

Let \(\widehat S\) be the \(t\)-adic completion and \(\widehat F\) its fraction field. There is a canonical identification

\[
F/S\cong\widehat F/\widehat S.
\tag{20}
\]

Indeed \(F\cap\widehat S=S\). Every element of \(\widehat F\) has a finite pole, and its finite principal part can be represented by an element of \(F\), which proves surjectivity.

There is then a canonical isomorphism

\[
\boxed{
\operatorname{Hom}_S(F,F/S)\cong\widehat F,\qquad
m\longmapsto(a\longmapsto am\bmod\widehat S).
}
\tag{21}
\]

Here no continuity hypothesis on the character is imposed. Given an \(S\)-linear character \(\chi\), choose representatives \(b_k\in F\) of \(\chi(t^{-k})\). They satisfy
\[
tb_{k+1}-b_k\in S.
\]
Thus \(c_k=t^kb_k\) obeys
\[
c_{k+1}-c_k\in t^kS.
\]
The sequence converges to \(m\in\widehat F\), independently of the representatives. For each \(k\), \(t^{-k}m-b_k\in\widehat S\), which proves the asserted representation on all of \(F=S[t^{-1}]\). Uniqueness follows from \(\bigcap_k t^k\widehat S=0\).

Since a polynomial has finitely many coefficients, (21) gives

\[
\boxed{
\operatorname{Hom}_S(xF[x],F/S)\cong\prod_{j\ge1}\widehat F.
}
\tag{22}
\]

Explicitly, moments \(m_j\in\widehat F\) define
\[
\chi\!\left(\sum_{j\ge1}a_jx^j\right)
=\sum_{j\ge1}a_jm_j\pmod{\widehat S}.
\tag{23}
\]
The two characters in (12) are therefore exactly two completed moment sequences. If all moments belong to \(F\), they come from rational \(F\)-linear functionals. General completed moments need not do so.

This completion is a parametrization of characters already taking values in the original \(F/S\). The proof of actual \(H_I\)-membership still uses (3) over \(S\), grade by grade. No replacement of the target VOA by an analytic \(p\)-adic theory, and no extension of its state field to infinite inputs, is required.

The complementary [Mahler measure theorem](nodal-mahler-measure.md) identifies the completed characters that pass the actual divided negative-coordinate tests: after the prescribed degree-two Dirac shift, both are bounded integral measures on \(\mathbb Z_3\). Its explicit section operator has norm at most one, and its section source is a finite integral Dirac measure. Thus boundedness does not impose an extra hypothesis on the solutions constructed here; it follows from descent on the actual divided states. The full lattice condition (13) remains additional.

## When rational moments exist globally

Let \(N=\operatorname{im}J\), and let \(\bar\beta:N\to F/S\) be the well-defined prescribed character when (13) holds. A single pair of \(F\)-linear moment functionals exists exactly when the pullback extension

\[
0\longrightarrow S\longrightarrow
\{(n,f)\in N\oplus F:\bar\beta(n)=f+S\}
\longrightarrow N\longrightarrow0
\tag{24}
\]

splits over \(S\). A splitting is exactly an \(S\)-linear lift \(N\to F\). Since \(N\) is torsion-free, such a lift extends \(F\)-linearly to its span, and then to the full polynomial ambient space. Thus ordinary injectivity of \(F/S\) does not assert a splitting of (24).

There is a useful sufficient boundedness condition. If

\[
N_{\le d}
=N\cap(xF[x]_{\le d})^2
\]

is finitely generated over \(S\) for every \(d\), then \(N\) is free over \(S\), and (24) splits. To prove this, \(N_{\le d}\) is saturated in \(N_{\le d+1}\), since multiplication by a nonzero scalar does not change polynomial degree. The successive quotients are finite free, so one can choose compatible bases inductively. Their union is a basis of \(N\).

A coefficient bound depending on \(d\) implies this hypothesis. So does a uniform valuation bound, for degree at most \(d\), on evaluations at \(d+1\) fixed distinct points of \(S\): the inverse Vandermonde matrix bounds the coefficients. Such a bound on the actual image \(N\) would promote the completed construction to rational global moments. No such bound is inferred merely from coordinate integrality on a smaller auxiliary order.

The distinction can occur even for rationally defined graded data. For a module illustration only, take \(S=\mathbb Z_{(3)}\), choose \(m\in\mathbb Z_3\setminus\mathbb Q\), and rational integer approximants \(a_k\) with \(a_k\equiv m\pmod{3^k}\). On a free direct sum with generators \(e_k\), set
\[
P(e_k)=3^{-k}x,\qquad
\alpha(e_k)=a_k3^{-k}\pmod S.
\]
Every finite set of moment congruences has a rational solution, obtained from a sufficiently accurate \(a_N\). All exact \(S\)-linear relations among the \(P(e_k)\) have zero prescribed character. But a rational global moment would have to equal \(m\), which is impossible. The character given by (23) still exists. This illustrates the extension issue; it is not a VOA or a counterexample to the target proposition.

## Scope

The new positive statement is the exact actual-lattice criterion (13), including arbitrary polynomial characters for both the first and second sewing coefficients, and its finite-feasibility form (19). It solves the current equations symbolically first, then isolates descent to the original correction module. The criterion has not been verified universally on \(\pi(A+C)\).

Failure of (13) would exclude this specified polynomial-character construction, not every completed \(H_I\) correction. Rationalization can erase integral nodal torsion, and complementary Virasoro components remain outside the ansatz. No universal six-input solution or Lin–Pei vanishing is claimed.
