# Framed critical residue

The framed hypothesis reduces the missing dyadic part of Lin–Pei to an explicit residue of actual code-module cosets. Only frame constituents of multiplicity one or two can matter modulo four. The relevant shortened projection codes are respectively Type II self-dual codes or their codimension-one subcodes. This is a structural reduction for every holomorphic framed VOA, without a central-charge or family enumeration.

There is also a sharp obstruction to replacing this problem by ordinary invariant theory: in every degree \(48n\), a nonnegative integral Ising invariant polynomial with vacuum coefficient one has character \(j^n+1\). An explicit code-multiplicity argument proves that this polynomial cannot be the decomposition polynomial of a framed VOA. Thus polynomial modular invariance, integrality, positivity and vacuum normalization together still omit a genuinely necessary realization constraint.

These are author derivations from the cited structure theorem. They do not establish the remaining dyadic congruence for all framed VOAs and have not received a separate independent review.

## Scope and notation

Let \(V\) be an actual holomorphic framed VOA with central charge \(24n>0\), and put

\[
L=48n,\qquad d_n=\dim V_n.
\]

Fix its full Virasoro frame \(L(1/2,0)^{\otimes L}\). Denote the three Ising characters by \(x=\chi_0\), \(y=\chi_{1/2}\), and \(z=\chi_{1/16}\). The code \(C\subseteq\mathbb F_2^L\) records constituents without \(1/16\)-factors; the code \(D\subseteq\mathbb F_2^L\) records the \(1/16\)-support. The same symbols \(x,y,z\) also denote independent polynomial variables when an identity is explicitly described as polynomial.

The [partial-energy theorem](mirror-critical-residue.md) applied to one Ising factor gives \(3\mid d_n\): the cleared energy \(16L_0^{\mathrm{Ising}}\) has integral spectrum and critical trace \(d_n/3\). Consequently the remaining framed assertion is exactly

\[
4\mid n d_n.
\tag{1}
\]

This note uses that accepted trace result and does not repeat its proof.

## Actual branching formula

For an actual holomorphic framed VOA, \(C=D^\perp\), \(C\) is even, \(D\) is triply even, and \(\mathbf1\in D\). Moreover,

\[
V=\bigoplus_{\alpha\in D}V^\alpha
\]

is an actual \(D\)-graded simple-current extension of the code VOA \(V_C\). These are [Dong–Griess–Höhn, Theorem 2.19](https://arxiv.org/html/q-alg/9707008) and [Lam–Yamauchi, Theorems 5.5 and 5.6](https://arxiv.org/html/math/0605176). The latter paper's Theorem 5.17 characterizes the possible code pairs, while the modules and their compatible multiplication remain part of the extension data.

Fix \(\alpha\in D\), put \(S=\operatorname{supp}\alpha\), \(w=|S|\), and use the following shortened and projected codes:

\[
C_\alpha=C\cap\mathbb F_2^S,\qquad
E_\alpha=\pi_{S^c}C,\qquad
R_\alpha=\pi_S D.
\]

Here shortening means that all coordinates outside the indicated set vanish; projection simply forgets those coordinates. The actual module \(V^\alpha\) determines a coset

\[
\Gamma_\alpha=\bar\gamma_\alpha+E_\alpha
\subseteq\mathbb F_2^{S^c}.
\]

It records the outside \(1/2\)-words of its frame constituents. The parameter describing the projective representation on the support \(S\) can distinguish code modules with the same frame character. It is not an extra scalar factor in that character.

By Lam–Yamauchi's induced-module description, Theorem 4.3 and Corollary 4.8, and the explicit multiplicity statement in the proof of Lemma 6.5, every distinct frame constituent of \(V^\alpha\) has multiplicity

\[
m_\alpha=[C_\alpha:H_\alpha]
=2^{\dim C_\alpha-w/2},
\tag{2}
\]

where \(H_\alpha\subseteq C_\alpha\) is doubly even and self-dual on \(S\). Such an \(H_\alpha\) exists by their Theorem 5.5. Since

\[
C_\alpha=R_\alpha^\perp
\quad\text{inside }\mathbb F_2^S,
\]

define the nonnegative integer

\[
e_\alpha=\frac w2-\dim R_\alpha;
\qquad m_\alpha=2^{e_\alpha}.
\tag{3}
\]

The exact branching character is therefore

\[
\chi_{V^\alpha}
=2^{e_\alpha}z^w
W_{\Gamma_\alpha}(x,y),
\qquad
W_\Gamma(x,y)=\sum_{\beta\in\Gamma}
x^{L-w-\mathrm{wt}(\beta)}y^{\mathrm{wt}(\beta)}.
\tag{4}
\]

The zero word has \(e_0=0\), \(\Gamma_0=C\), and formula (4) includes the code VOA itself. Formula (4) concerns the actual modules in \(V\). Choosing arbitrary cosets with the right parity is not a construction of a framed VOA.

All vectors in \(E_\alpha\) have even weight, because a codeword of \(C\) is even and pairs evenly with \(\alpha\in D\). Integral conformal grading gives the additional necessary condition

\[
\mathrm{wt}(\beta)\equiv w/8\pmod2
\qquad(\beta\in\Gamma_\alpha).
\tag{5}
\]

## Low multiplicity reduction

Triply evenness has a useful polarized consequence. For \(\alpha,\delta\in D\), the intersection \(|\operatorname{supp}\alpha\cap\operatorname{supp}\delta|\) is divisible by four. Thus \(R_\alpha\) is doubly even; in particular it is self-orthogonal. It contains the all-one word on \(S\).

It follows that:

* \(e_\alpha=0\) means \(R_\alpha\) is a Type II self-dual binary code on \(S\).
* \(e_\alpha=1\) means \(R_\alpha\) has codimension one in a Type II self-dual code \(H_\alpha\).
* \(e_\alpha\ge2\) makes the entire sector \(V^\alpha\) invisible modulo four.

This conclusion includes the actual multiplicity, rather than just the number of inequivalent frame constituents. An irreducible \(V_C\)-module need not be multiplicity-free on the frame.

Let \(A(q),B(q),S(q)\in\mathbb Z[[q]]\) be the Ising descendant series normalized by their top weights:

\[
x=q^{-1/48}A(q),\qquad
y=q^{23/48}B(q),\qquad
z=q^{1/24}S(q).
\]

Here \(A(q)=1+O(q^2)\), \(B(q)=1+O(q)\), and \(S(q)=\prod_{r\ge1}(1+q^r)\). Set

\[
a_\alpha(b)=\#\{\beta\in\Gamma_\alpha:
\mathrm{wt}(\beta)=b\}.
\]

For a fixed \((\alpha,b)\), define

\[
K_n(w,b)=
[q^{\,n-w/16-b/2}]
A(q)^{L-w-b}B(q)^bS(q)^w,
\tag{6}
\]

with value zero if the displayed exponent is negative or not integral. Formula (4) gives

\[
d_n=\sum_{\alpha\in D}2^{e_\alpha}
\sum_{b=0}^{L-w}a_\alpha(b)K_n(w,b).
\tag{7}
\]

Only \(w\le16n\) and \(b\le2n-w/8\) occur in this finite critical sum. In particular, it depends only on these initial portions of the actual coset weight enumerators, not on their full characters.

For odd \(n\), the exact unresolved condition is

\[
\sum_{\substack{\alpha\in D\\e_\alpha=0}}
\sum_b a_\alpha(b)K_n(w,b)
+2\sum_{\substack{\alpha\in D\\e_\alpha=1}}
\sum_b a_\alpha(b)K_n(w,b)
\equiv0\pmod4.
\tag{8}
\]

For \(n\equiv2\pmod4\), it is

\[
\sum_{\substack{\alpha\in D\\e_\alpha=0}}
\sum_b a_\alpha(b)K_n(w,b)
\equiv0\pmod2.
\tag{9}
\]

For \(4\mid n\), no dyadic condition remains. Both (8) and (9) are necessary and sufficient for (1), given the actual framed branching data.

Writing \(d=\dim D\) gives a further uniform cutoff:

\[
e_\alpha\ge w/2-d.
\tag{10}
\]

Thus the nonzero words relevant to (8) have \(w\le\min(16n,2d+2)\), while those relevant to (9) have \(w\le\min(16n,2d)\). These are structural cutoffs, not an enumeration of particular codes.

## Global energy boundary

The single-Ising denominator test is not merely weak because it uses too few frame factors. No integer linear combination of all frame energies with integral spectrum on the whole VOA can supply a dyadic denominator.

Indeed, suppose \(a_i\in\mathbb Z\) and \(\sum_i a_iL_0^{(i)}\) has integral spectrum on \(V\). Since \(\mathbf1\in D\), the all-\(\sigma\) sector is present. Its ground frame vector has joint conformal weights \((1/16,\ldots,1/16)\), so

\[
\sum_i a_i\equiv0\pmod{16}.
\]

The critical trace identity for this energy combination has coefficient

\[
\frac{\sum_i a_i}{48},
\]

whose denominator divides three. This argument concerns global spectral integrality. The all-\(\sigma\) sector starts at weight \(L/16=3n>n\), so it places no such restriction on the sharper energy lattice obtained from critical support alone.

## Positive polynomial obstruction

The Ising modular matrices are

\[
\rho(S)=\frac12
\begin{pmatrix}
1&1&\sqrt2\\
1&1&-\sqrt2\\
\sqrt2&-\sqrt2&0
\end{pmatrix},\qquad
\rho(T)=e^{-2\pi i/48}
\operatorname{diag}(1,-1,e^{2\pi i/16}).
\]

Actual decomposition polynomials are invariant under this action when their degree is \(48n\). Full one-point blocks justify that invariance; it is not inferred from independence of products of ordinary characters. See [Dong–Griess–Höhn, proof of Theorem 2.19 and Section 5](https://arxiv.org/html/q-alg/9707008).

The following cubic polynomial is already invariant under both matrices:

\[
p(x,y,z)=(x^2-y^2)z.
\tag{11}
\]

It appears explicitly as \(p_1\) in [Höhn's thesis, Section 4.1](https://arxiv.org/html/0706.0236). On actual Ising characters it is the constant one. For completeness, write

\[
a=\sqrt{\theta_3/\eta},\quad
b=\sqrt{\theta_4/\eta},\quad
c=\sqrt{\theta_2/\eta},\qquad
x=(a+b)/2,\quad y=(a-b)/2,\quad z=c/\sqrt2.
\]

The theta identity \(\theta_2\theta_3\theta_4=2\eta^3\) gives \(p=abc/\sqrt2=1\), with the usual branches fixed by the \(q\)-expansion.

Let

\[
A_0(x,y)=\frac{(x+y)^{16}+(x-y)^{16}}2,
\qquad E(x,y,z)=A_0(x,y)+128z^{16}.
\tag{12}
\]

This \(E\) is an actual \(E_8\) frame decomposition polynomial, and its character is \(E_4/\eta^8\). Höhn records \(E^3\) as his invariant \(p_4\). Therefore \(E^{3n}\) is invariant of degree \(48n\) and has character \(j^n\).

Consider the homogeneous polynomial

\[
F_n=E^{3n}+p^{16n}.
\tag{13}
\]

It has all of the following properties:

* It is invariant under the exact Ising \(S,T\) representation.
* All of its coefficients are nonnegative integers.
* Its vacuum coefficient \([x^{48n}]F_n\) is one.
* Every monomial has integral conformal weight and a \(\sigma\)-exponent divisible by eight.
* Its character is exactly \(j^n+1\).

Only nonnegativity needs explanation. The perturbation in (13) has \(z\)-exponent \(16n\). The coefficient of that \(z\)-power in \(E^{3n}\) is

\[
\binom{3n}{n}128^n A_0(x,y)^{2n}.
\]

Coefficientwise,

\[
A_0(x,y)\ge(x^2+y^2)^8,
\]

because \(\binom{16}{2k}\ge\binom8k\). Hence this coefficient dominates the absolute coefficient polynomial of \((x^2-y^2)^{16n}\), namely \((x^2+y^2)^{16n}\). The monomials added by the perturbation have lowest conformal weights \(n+k\), so integral grading is also preserved.

Thus even positivity and vacuum normalization do not repair the scalar invariant-ring approach. For \(12\nmid n\), its character has the wrong Lin–Pei residue, using the accepted congruence \([q^0]P(j)\equiv P(0)\pmod{24}\).

The same proof allows \(E^{3n}+3p^{16n}\), since \(\binom{3n}{n}128^n\ge3\). Its character is \(j^n+3\), so it also passes the already proved ternary condition \(3\mid d_n\), while violating the dyadic condition whenever \(4\nmid n\). Thus separately adjoining the one-Ising trace divisibility does not make polynomial invariance sufficient.

### Exact failure of realization

There is a direct reason \(F_n\) cannot be the decomposition polynomial of any actual holomorphic framed VOA, even with a different frame code.

Its \(z^0\)-part would have to be \(W_C=A_0^{3n}\). Evaluation at \((1,1)\) would then give

\[
|C|=2^{45n},\qquad \dim D=48n-45n=3n.
\]

For every actual sector with \(w=16n\), (10) forces

\[
e_\alpha\ge 8n-3n=5n.
\]

Consequently every coefficient of the \(z^{16n}\)-part of an actual decomposition polynomial with this \(z^0\)-part would be divisible by \(2^{5n}\). But (13) has

\[
[x^{32n}z^{16n}]F_n
=\binom{3n}{n}128^n+1,
\]

which is odd. This is a contradiction to actual code-module multiplicity. The formal construction is therefore an explicit obstruction to a proposed proof method, not a VOA counterexample or a claimed modular-invariant realization.

For the variant with perturbation \(3p^{16n}\), the final coefficient is \(\binom{3n}{n}128^n+3\), and exactly the same contradiction applies.

## Remaining theorem

The surviving question is whether actual compatible simple-current choices force (8) and (9). The frame structure theorem supplies the cosets, their multiplicities, integral top weights and fusion compatibility. It does not state the required critical coset-enumerator congruence. The polynomial obstruction above shows why discarding those data loses information necessary even for parity.

The Ganter–Laures result does not fill this step: [arXiv:2103.13636, Corollary 6.1(ii)](https://arxiv.org/html/2103.13636) concerns the classes associated with self-dual ternary codes in their lattice construction. It does not assert a topological modular forms realization for every binary-code framed VOA.

The useful next target is therefore the global constraint on the actual \(\Gamma_\alpha\) with \(e_\alpha=0,1\), or an integral theorem for the complete framed extension data retaining those multiplicities. An invariant theorem only for the symmetrized polynomial over \(\mathbb Z\), even with coefficient positivity, cannot suffice.
