# Local holomorphic factor and character divisor

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full and the current status consulted for the continuation from `2e9d65c`. This note replaces the earlier local current factor by an arbitrary actual holomorphic factor. A finite interval carrying such a factor forces a polynomial divisor in every cyclic endpoint, including the shortest endpoint. A second theorem gives a concrete obstruction in universal permutation bases: sufficiently large prime degree excludes every such local factor generated below an explicit threshold growing linearly with the permutation degree. The threshold comes from the two actual twisted boundary sectors in every nonvacuum open chain. No family divisibility scan or unitarity assumption is used.

## Actual factor premise

Retain the paired base and actual extensions from [open-chain commutant](open-chain-commutant.md):

\[
c(U)=24N,
\qquad \operatorname{Rep}(U)\simeq\mathcal C\boxtimes\mathcal C^{\mathrm{rev}},
\qquad s=|\operatorname{Irr}\mathcal C|,
\]

\[
P_k(j)=\operatorname{ch}W_k=\operatorname{Tr}X^k,
\qquad
F(T,j)=\det(T-X)=T^s+\sum_{r=1}^s(-1)^r e_r(j)T^{s-r}.
\tag{1}
\]

The [spectral integrality theorem](paired-character-spectral-integrality.md) gives \(P_k,e_r\in\mathbb Z[j]\). Fix an interval length \(\ell\). The premise is an actual grading-compatible factor

\[
\boxed{B_\ell\cong H\otimes C,\qquad c(H)=24h,\quad h\ge1,}
\tag{2}
\]

where \(H\) is an eligible holomorphic VOA and its conformal vector has the commuting complement supplied by this tensor decomposition. Put

\[
A(j)=\operatorname{ch}H=P_H(j)\in\mathbb Z[j],
\qquad \deg A=h.
\tag{3}
\]

The same argument applies when (2) is obtained by the usual regular holomorphic-subVOA splitting: every ordinary module of the regular holomorphic subVOA is a sum of its vacuum module, and the vacuum multiplicity space is its commutant. The commuting complementary conformal vector and compatible grading are retained. A categorical Witt-trivial subcategory, a putative character factor, or a vector-space summand does not establish (2).

The actual unit inclusions of open chains place \(q=\lfloor k/\ell\rfloor\) disjoint copies of \(H\) inside \(W_k\). They commute because their intervals are disjoint. Regular holomorphic splitting gives

\[
\boxed{W_k\cong H^{\otimes q}\otimes K_k,
\qquad c(K_k)=24(Nk-hq).}
\tag{4}
\]

The commutant \(K_k\) is a strongly rational holomorphic tensor factor and inherits CFT type. Its central charge is nonnegative; if it is zero, the factor is trivial. Its character is therefore an integral polynomial in \(j\). In particular,

\[
\boxed{A(j)^{\lfloor k/\ell\rfloor}\mid P_k(j)
\quad\text{in }\mathbb Z[j].}
\tag{5}
\]

This is where actual noncurrent multiplication enters: the factorization of the vertex operators identifies the commutant character and supplies integral polynomial divisibility. Merely knowing the central charge or the representation category does not give (5).

## Downward divisor transfer

Factor the monic polynomial over the integers as

\[
A(j)=\prod_f f(j)^{a_f},
\tag{6}
\]

where the \(f\) are distinct monic irreducible polynomials. Then

\[
\boxed{
\prod_f f(j)^{\lceil k a_f/\ell\rceil}\mid P_k(j)
\quad(k\ge1),
\qquad
\prod_f f(j)^{\lceil r a_f/\ell\rceil}\mid e_r(j)
\quad(1\le r\le s).
}
\tag{7}
\]

To prove this, fix \(f\) and use the discrete valuation \(v_f\) on \(\mathbb Q(j)\), normalized by \(v_f(f)=1\). Extend it to a splitting field of \(F\). Let \(\lambda_1,\ldots,\lambda_t\) be the distinct nonzero eigenvalues, with positive integer multiplicities \(m_i\). For every \(k\),

\[
P_k=\sum_{i=1}^t m_i\lambda_i^k.
\tag{8}
\]

No diagonalizability assumption is needed for this trace identity. The inverse of the fixed Vandermonde matrix \((\lambda_i^r)_{0\le r<t,\,1\le i\le t}\) expresses each \(m_i\lambda_i^k\) as a fixed linear combination of \(P_k,\ldots,P_{k+t-1}\). Equation (5) therefore gives a constant \(C_i\), independent of \(k\), such that

\[
k\,v_f(\lambda_i)
\ge a_f\lfloor k/\ell\rfloor+C_i.
\tag{9}
\]

Here \(v_f(m_i)=0\), because the residue characteristic of this polynomial valuation is zero. Divide by \(k\) and let \(k\) grow to obtain

\[
v_f(\lambda_i)\ge a_f/\ell.
\tag{10}
\]

Every trace summand in (8) then has valuation at least \(k a_f/\ell\), and every product defining \(e_r\) has valuation at least \(r a_f/\ell\). The resulting valuations of the rational polynomials are integers. This proves divisibility over \(\mathbb Q[j]\), and monicity plus Gauss's lemma gives (7) over \(\mathbb Z[j]\).

In particular,

\[
\boxed{\operatorname{rad}A\mid P_k\quad\text{for every }k\ge1.}
\tag{11}
\]

If \(A\) is squarefree, its entire polynomial divides every endpoint character. If it has repeated factors, (7), rather than full divisibility by \(A\), is the conclusion. Thus repeated roots must not be replaced by their original multiplicities when extracting the constant divisor.

The shortest endpoint has degree \(N\), so the same argument also gives the necessary degree bound \(\sum_f\lceil a_f/\ell\rceil\deg f\le N\). In particular, a squarefree factor character of degree greater than \(N\) cannot occur in any finite interval, even when its central charge fits inside that longer interval.

The radical statement also has a finite proof. At each root \(\alpha\) of \(A\), (5) makes

\[
P_\ell(\alpha)=\cdots=P_{\ell+s-1}(\alpha)=0.
\tag{12}
\]

The Vandermonde argument applied to the distinct nonzero eigenvalues of \(X\) at \(j=\alpha\) forces every eigenvalue to vanish. Therefore every power trace vanishes there. Only these \(s\) consecutive actual endpoints are needed for radical transfer; the stronger multiplicity estimate uses the arbitrary disjoint packing in (4).

All permutation endpoints have character \(\prod_cP_{|c|}\), one factor for each permutation cycle. Hence their characters are also divisible by \(\operatorname{rad}A\). If \((\operatorname{rad}A)(0)\ne0\), then

\[
(\operatorname{rad}A)(0)\mid P_k(0),
\tag{13}
\]

and likewise for every permutation endpoint. If that value is zero, all these endpoint values are zero.

For a charge-24 factor, \(A=j+a\) is squarefree. The established charge-24 theorem gives \(12\mid a\), since \(A(0)\equiv\dim H_1\pmod{24}\). Thus

\[
\boxed{\text{one actual local holomorphic charge-24 factor}
\Longrightarrow12\mid P_k(0)\text{ for every cyclic or permutation endpoint}.}
\tag{14}
\]

This permits a current-free factor. It is independent of an affine \(E_8\) ideal and is stronger than the required endpoint Lin–Pei condition. It does not construct the factor in (2).

## Finite generation threshold

Suppose every nonvacuum simple \(U\)-module has lowest weight at least \(g>0\). A nonvacuum open-chain summand must leave the vacuum label and return, so it contains at least two nonvacuum tensor factors. Consequently

\[
\boxed{(B_\ell)_{<2g}=(U^{\otimes\ell})_{<2g}.}
\tag{15}
\]

This is an equality of the actual low-weight subspaces. Their products are the inherited products in the actual extension.

If the embedded factor \(H\) in (2) is generated as a vertex algebra by homogeneous states of weights strictly below \(2g\), all its generators lie in \(U^{\otimes\ell}\). Since that is a vertex subalgebra,

\[
\boxed{H\subseteq U^{\otimes\ell}.}
\tag{16}
\]

Strong generation in this range is sufficient, but only vertex-algebra generation is needed. Thus the search for a local factor with this generation bound reduces to an actual tensor-base factor. This is a finite weight threshold on the generating states, not a claim that holomorphicity or all VOA identities can be checked in a finite truncation.

## Twisted factor obstruction in a universal base

Let the original target have charge \(24n\), character \(f(\tau)=P(j(\tau))\), and let \(m\ge3\) be an odd prime. Set

\[
T=V^{\otimes m},
\qquad U=T^{C_m}.
\tag{17}
\]

This is one of the actual universal paired bases constructed in [open-chain commutant](open-chain-commutant.md#universal-permutation-base). Use the pointed labels

\[
(a,b)=(i-j,i+j),
\qquad q(a,b)=ab/m=(i^2-j^2)/m,
\]

where \(a\) is the deck flux and \(b\) its character label. This choice makes the diagonal pairing the electric endpoint \(V^{\otimes m}\). Every nonidentity deck twist has minimum

\[
\rho=n(m-1/m)\ge8n/3>2.
\tag{18}
\]

Every nonvacuum open-chain path begins, after any vacuum padding, with some \(U_{0i}\), \(i\ne0\), and ends with some \(U_{j0}\), \(j\ne0\). Their fluxes are \(-i\) and \(j\), respectively. Both are nonzero; primality of \(m\) makes both underlying deck permutations full \(m\)-cycles. The two boundary factors each have lowest weight at least \(\rho\), while every internal factor has nonnegative weight. Thus the sharper threshold is

\[
\boxed{(B_\ell)_{<2\rho}=(U^{\otimes\ell})_{<2\rho}
\quad\text{for every }\ell.}
\tag{18a}
\]

Consequently every local factor generated in weights strictly below \(2\rho\) lies in \(U^{\otimes\ell}\), independently of whether \(V\) has currents. The extension can have low-weight untwisted modules; it is the necessary pair of nonzero-flux boundary modules that supplies (18a).

Assume such a nontrivial factor \(H\) of charge \(24h\) exists. By (18a) and the generating-state argument of (16), the group \(C_m^\ell\) acts trivially on \(H\) inside

\[
\mathcal T=V^{\otimes m\ell}.
\]

Regular holomorphic splitting gives \(\mathcal T\cong H\otimes D\). The diagonal deck permutation \(\gamma\), cycling all \(\ell\) blocks simultaneously, is therefore \(1_H\otimes\gamma_D\). Its actual twisted modules and commuting insertions factor by the ordinary character of \(H\). This uses the tensor product of the actual vertex operators, not just the resolved character formula.

The ordinary trace and the diagonal deck cover traces are

\[
\operatorname{ch}\mathcal T=f(\tau)^{m\ell},
\qquad Z_{1,\gamma}(\tau)=f(m\tau)^\ell,
\qquad
Z_{\gamma,\gamma^b}(\tau)=
\varepsilon_b f((\tau+b)/m)^\ell,
\tag{19}
\]

where a choice of twisted-sector normalization may introduce nonzero constant phases \(\varepsilon_b\). They do not affect zeros. The covering traces are the actual permutation-twisted traces; see [Barron–Dong–Mason, Theorem 3.9 and §6](https://arxiv.org/html/math/9803118) and the coherent normalization in [universal orbifold](universal-orbifold.md).

Let \(\alpha\) be any root of \(A=P_H\), and choose \(\tau\) in the upper half-plane with \(j(\tau)=\alpha\). The complementary twisted trace functions are holomorphic there. Their factorization by \(A(j(\tau))\) therefore forces

\[
\boxed{
P(\alpha)=0,
\quad P(j(m\tau))=0,
\quad P(j((\tau+b)/m))=0\quad(0\le b<m).
}
\tag{20}
\]

The last \(m+1\) values are all cyclic degree-\(m\) isogeny neighbors of \(\alpha\), counted with multiplicity. This is the moduli interpretation of the classical modular polynomial \(\Phi_m\); see [Sutherland, Lecture 22, §22.1](https://math.mit.edu/classes/18.783/2023/LectureNotes22.pdf). Thus a local low-generated holomorphic factor forces the whole isogeny fiber to lie in the finite root set of the original character polynomial.

There is an exact finite polynomial test. Divide \(P(Y)^{m+1}\) by the monic polynomial \(\Phi_m(X,Y)\) over \(\mathbb Z[X]\), and write the remainder as \(\sum_{r=0}^{m}R_r(X)Y^r\). Then (20) implies

\[
\boxed{\operatorname{rad}A\mid
\gcd\bigl(P,R_0,\ldots,R_m\bigr)
\quad\text{in }\mathbb Q[X].}
\tag{21}
\]

Indeed, if every root of \(\Phi_m(\alpha,Y)\) is a root of \(P\), its multiplicity in \(\Phi_m\) is at most \(m+1\), so \(\Phi_m(\alpha,Y)\mid P(Y)^{m+1}\). The converse support condition follows as well. This test concerns an actual tensor-factor premise and its twisted multiplication; it is not another formal seed-positivity test.

## Uniform exclusion for a large prime

For completeness, a direct bound avoids any classification of the roots of \(P\). For a fixed pair of complex elliptic curves \(E,E'\), the degree form on \(\operatorname{Hom}(E,E')\) is the squared Euclidean norm after a fixed rescaling of complex uniformization. A nonzero difference of two homomorphisms has positive integral degree, so the homomorphism lattice has pairwise distance at least one in that norm.

The degree-\(m\) homomorphisms lie on a circle of radius \(\sqrt m\). Adjacent points on this circle have angular separation at least \(2\arcsin(1/(2\sqrt m))\). The total number of these homomorphisms is at most

\[
\frac{\pi}{\arcsin(1/(2\sqrt m))}\le2\pi\sqrt m.
\tag{22}
\]

Maps differing by \(-1\) on the target have the same kernel. Conversely, two isogenies with the same kernel differ by an isomorphism of their targets. Thus at most \(\pi\sqrt m\) of the \(m+1\) cyclic subgroups can have any one prescribed target isomorphism class. Every complex elliptic curve therefore has at least

\[
\frac{m+1}{\pi\sqrt m}
\tag{23}
\]

distinct degree-\(m\) isogeny neighbors. Extra automorphisms increase the number of maps per kernel and strengthen this bound; the bound includes \(j=0,1728\) and CM curves.

Since \(P\) has degree \(n\), (20) is impossible whenever \((m+1)/(\pi\sqrt m)>n\). A convenient uniform choice is any odd prime

\[
m>16n^2.
\tag{24}
\]

Combining the actual gap, tensor splitting and twisted traces proves

\[
\boxed{
\begin{gathered}
m>16n^2\text{ prime},\quad U=(V^{\otimes m})^{C_m}
\\
\Longrightarrow\text{ no finite }B_\ell\text{ contains a nontrivial holomorphic}
\\
\text{charge-}24h\text{ factor generated in weights }<2n(m-1/m).
\end{gathered}}
\tag{25}
\]

The statement includes arbitrary interval length and arbitrary positive \(h\), and follows from the actual twisted factorization rather than current levels or current-charge saturation. In particular, for any proposed fixed finite generating-weight bound, one can choose an odd prime \(m\) for which this entire factor mechanism is excluded in every interval. Equivalently, any nontrivial local holomorphic charge-\(24h\) factor in these bases must require a generator of weight at least \(\lceil2n(m-1/m)\rceil\).

The obstruction does not exclude holomorphic factors whose generators enter the extension sectors at or above the threshold in (18a). It also does not apply to arbitrary other paired bases. The positive divisor transfer (7) and (14) remains available whenever an actual local factor is constructed. For the universal bases in (25), a successful use of that mechanism must first reach genuinely new extension-sector products; tensor-base or bounded low-weight generation cannot supply the premise. Universal Lin–Pei remains unresolved.
