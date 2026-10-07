# Critical parity for a current-free nine-block Pauli extension

This note completes the two-primary calculation at central charge \(144\) for the actual sign-code construction. The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern its scope. It uses the established real-thirty-two Pauli representation and the [joint sign-code construction](pauli-sign-code-current-free.md). The arithmetic proof passed its single [independent whole-file review](../msg/modular-pauli-sign-code-six-parity-review-2026-10-07.md); the actual physical normalization has a separate [seven-display audit](../msg/fusion-code-nine-critical-physical-audit-2026-10-07.md).

## Result

Let \(C\leq\mathbb F_2^9\) contain \(\mathbf1\), have minimum nonzero weight at least three, and separate every pair of coordinates. Put

\[
B=C/\langle\mathbf1\rangle,\qquad s=\dim B,\qquad
E=A\oplus B,\qquad A\cong\mathbb F_2^{10}.
\tag{1}
\]

Use the canonical joint Pauli and block-volume action on \(V=V_{D_{144}^+}\). For every coherent magnetic choice \(\beta\), its actual strongly rational holomorphic extension \(X_{C,\beta}\) satisfies

\[
\boxed{(X_{C,\beta})_1=0,\qquad
X_{C,\beta}\text{ is unframed},\qquad
6\mid\dim(X_{C,\beta})_6.}
\tag{2}
\]

Existence, the first two conclusions, and the factor three are supplied by the joint construction. The proof here gives critical evenness for every coherent choice. This is a family of actual current-free unframed VOAs, not a claim about an arbitrary VOA of charge \(144\). The explicit code \(C_9\) in the joint construction has parameters \([9,5,3]\), so the hypotheses are nonempty; its joint group has rank fourteen and \(2^{91}\) coherent magnetic choices. These choices are not asserted to be pairwise nonisomorphic.

## Block parity coefficient

Write

\[
f(x)=\prod_{j\geq0}(1+x^{2j+1}),\qquad
E_m(x)=\frac{f(x)^m+f(-x)^m}{2},\qquad
O_m(x)=\frac{f(x)^m-f(-x)^m}{2}.
\tag{3}
\]

These are integral series supported in even and odd degrees, respectively. For \(m=2^a\), every coefficient of \(O_m\) is divisible by \(m\). Indeed, cyclically permute the \(m\) fermion colors in the exterior monomials of an odd total degree. A nontrivial stabilizer contains the order-two color rotation, which pairs equal occupations and makes the total degree even. Hence every such orbit has length \(m\). This is a counting argument on an exterior basis; no signs are inserted in that count.

For one quarter-twisted block, \(m=16\). Direct binomial expansion through degree six gives

\[
\begin{aligned}
E_{16}(x)&=1+120x^2+2076x^4+17344x^6+O(x^8),\\
O_{16}(x)&=16x+576x^3+6304x^5+O(x^7).
\end{aligned}
\tag{4}
\]

At quarter degree six, a block occupation parity \(\nu\in\mathbb F_2^9\) has even weight. Its restriction to \(C\) is therefore a character of \(B\). If \(t=\operatorname{wt}\nu\), its multiplicity is

\[
Q_t=[x^6]E_{16}(x)^{9-t}O_{16}(x)^t.
\tag{5}
\]

For \(a\in B^*\), let \(m_a\) be the sum of (5) over the parity patterns whose character is \(a\). Equivalently, these are the actual character multiplicities of the sign group on the degree-six excitation space of one quarter branch. The all-one word acts trivially at this even degree, so this definition does not require choosing a representative of \(B\).

All \(Q_t\) with \(t\geq4\) are divisible by \(16^4\). The only other possibilities are \(t=0,2\). Equation (4) gives

\[
\begin{aligned}
Q_2={}&16^2(7\cdot2076+21\cdot120^2)
+2\cdot16\cdot576\cdot7\cdot120
+576^2+2\cdot16\cdot6304\\
={}&97150976\equiv0\pmod{512},\\
Q_0={}&9\cdot17344+9\cdot8\cdot120\cdot2076
+84\cdot120^3\\
={}&163244736\equiv192\pmod{512}.
\end{aligned}
\tag{6}
\]

The zero parity pattern contributes only to the trivial character. No weight-two pattern has trivial character, by coordinate separation. In fact the latter fact is stronger than needed here, since every \(Q_2\) already vanishes modulo \(512\). Thus

\[
m_a\equiv
\begin{cases}192\pmod{512},&a=0,\\0\pmod{512},&a\ne0.\end{cases}
\tag{7}
\]

The calculation concerns all character multiplicities simultaneously; it is not a sample over extension choices.

## Anisotropic flux

Fix a flux \(x=(v,b)\in A\oplus B\) with \(q(v)=1\), where \(q\) is the established plus-type quadratic form on \(A\). Its actual minimum is \(9/2\). The two ground lines have opposite current charges \(\pm36\); at weight six their charges lie in \([30,42]\) and its negative. An insertion outside \(v^\perp\oplus B\) reverses this current and has zero critical trace.

The ordinary coherent centralizer operators commute. An outside insertion exchanges the two ground lines, so their characters on \(H=v^\perp\oplus B\) agree. Denote that character by \(\lambda_x\), and let \(\chi_x\) be the actual character selected by the magnetic extension. Then

\[
\delta_x=\lambda_x\chi_x^{-1}\in H^*,\qquad
\delta_x(x)=-1,\qquad
\delta_x|_B=(-1)^a
\quad\text{for some }a\in B^*.
\tag{8}
\]

The middle equality uses actual self-insertion at ground weight \(9/2\), together with \(\chi_x(x)=1\). In particular it applies to \((v,b)\), not automatically to \((v,0)\).

The critical excess has quarter degree six. Its even creation parity is automatic. On each block there are sixteen complex creation spaces at every positive odd quarter degree, so (3)–(7) describe each branch exactly. A pure sign insertion \(c\in B\), represented by a codeword of weight \(d\), has excitation trace

\[
F_c=[x^6]f(x)^{16(9-d)}f(-x)^{16d},\qquad
\sum_{c\in B}(-1)^{a(c)}F_c=|B|m_a.
\tag{9}
\]

Complementing the representative multiplies that coefficient by \((-1)^6=1\), as required. Its actual two-branch trace is \(2\lambda_x(0,c)F_c\). The insertion \(x+(0,c)\) has the same selected critical trace: the coherent operators form an ordinary group representation, \(T_x(x)=e^{2\pi iL_0}=1\) on weight six, and \(\chi_x(x)=1\). These two insertion cosets together contribute \(4|B|m_a\) to the projector numerator.

For \(u\in v^\perp\setminus\{0,v\}\), both the Pauli matrix of \(u\) and its product with that of \(v\) have zero real trace in every block. The complex creation eigenvalues therefore occur in equal opposite pairs, independently of the sign insertion \(c\). The resulting excitation trace at quarter degree six is

\[
(-1)^{q(u)+1}A_6,
\qquad A_6=[z^3]f(z)^{72}
=\binom{72}{3}+72=59712.
\tag{10}
\]

The two ground lines give the factor two. Summing over \(c\in B\) kills these terms if \(a\ne0\). If \(a=0\), equation (8) gives \(\delta_x(v,0)=-1\). Hence \(q|_{v^\perp}+\ell\), with \(\delta_x(u,0)=(-1)^{\ell(u)}\), descends to a nonsingular quadratic form on \(v^\perp/\langle v\rangle\). Its Gauss sum on \(v^\perp\) is \(S_x=\pm32\), with terms one at both \(0,v\).

Divide the full numerator by \(|E|=1024|B|\). The exact selected multiplicity is therefore

\[
d_x=
\begin{cases}
m_a/256,&a\ne0,\\[2pt]
(m_0+A_6)/256-A_6S_x/512,&a=0.
\end{cases}
\tag{11}
\]

This retains the actual coherent ground character; no reference phase or independent flux sign is assigned. Now \(A_6\equiv320\pmod{512}\) and \(A_6/16=3732\) is even. Equations (7) and (11) prove that **every anisotropic selected critical space has even dimension**. No cross-flux reciprocity theorem or new phase classification is needed at this parameter.

## Untwisted contribution

The seed spinor starts at weight eighteen, above the critical grade. The untwisted contribution is the invariant part of the ordinary Neveu–Schwarz exterior Fock space at half-energy degree twelve. Put

\[
D_j=[z^j]f(z)^{24j},\qquad
M=[x^{12}]\bigl(\text{the }B\text{-invariant part of }f(x)^{32\cdot9}\bigr).
\tag{12}
\]

For every nonzero Pauli label, all sign insertions leave the critical trace equal to \(D_6\): the paired real spectra give \(f(x^2)^{144}\) or \(f(-x^2)^{144}\), whose degree-twelve coefficients agree. Thus the exact joint invariant dimension is

\[
d^{\mathrm{untw}}=\frac{M+1023D_6}{1024}.
\tag{13}
\]

Apply block parity with \(E_{32},O_{32}\). Since \(O_{32}\in32\mathbb Z[[x]]\), patterns of weight at least four contribute multiples of \(2^{20}\). Coordinate separation excludes invariant patterns of weight two. Consequently \(M\equiv[x^{12}]E_{32}^9\pmod{4096}\). On the other hand, in \((E_{32}+O_{32})^9\) only even powers of \(O_{32}\) contribute at degree twelve. Its weight-two term has coefficient \(\binom92=36\), so it too is divisible by \(36\cdot32^2\), hence by \(4096\). Therefore

\[
M\equiv D_{12}\pmod{4096},\qquad
d^{\mathrm{untw}}\equiv
\frac{D_{12}+1023D_6}{1024}\pmod4.
\tag{14}
\]

The right-hand dimension is divisible by four by the frozen [level-two replication argument](extraspecial-thirty-two-character-divisibility.md#integral-coefficient-and-untwisted-contribution). Thus the new untwisted contribution is itself four-divisible. This reuses the proved identity rather than rerunning its coefficient inventory.

## Pure sign ground contribution

The minimum-weight hypothesis leaves only pure sign classes represented by codewords of weight three at critical grade six. A representative of weight four instead has minimum eight. For a weight-three representative, the actual ground space is one chiral spin module for the ninety-six real fermions in its three negative blocks:

\[
K_c\cong S_{96}^{\pm},\qquad \dim K_c=2^{47}.
\tag{15}
\]

This also follows directly from the shifted lattice: the forty-eight half-integral coordinates independently choose signs subject to one even-parity constraint. The other seed lattice coset starts at weight twelve, so there is no second ground summand at grade six.

Every joint group element preserves these three blocks. Its raw Spin action on (15) has the following trace. A pure sign mask gives zero unless all three active blocks have the same sign, in which case the trace is \(\pm2^{47}\). A nonzero singular Pauli label has both positive and negative real directions and gives zero. An anisotropic label has forty-eight rotation angles \(\pm\pi/2\). The chiral-spin formula

\[
\operatorname{Tr}_{S_{96}^{\pm}}(g)
=\frac12\left(
\prod_{j=1}^{48}2\cos(\theta_j/2)
\ \pm\ \prod_{j=1}^{48}2i\sin(\theta_j/2)
\right)
\tag{16}
\]

makes that trace zero or \(\pm2^{24}\). Either choice of Spin preimage changes only its sign.

The actual coherent insertion differs by a scalar. The raw operator squares to a scalar sign, while the coherent operator is an involution; the comparison scalar is thus a fourth root of unity. Its actual trace is integral, because it is the trace of an involution. If the raw trace is nonzero, the comparison scalar must therefore be \(\pm1\). Every actual ground trace, including after multiplication by a selected character, is divisible by \(2^{24}\). The projector divides their sum by \(2^{10+s}\), giving

\[
2^{14-s}\mid \dim(K_c)_{\chi_c}.
\tag{17}
\]

Since \(s\leq8\), this is always even. For the explicit \(C_9\), \(s=4\) and the divisor is \(2^{10}\). No numerical ground-phase choice enters the argument.

## Completion and scope

Nonzero singular Pauli fluxes start at weight nine and cannot contribute. The untwisted term is four-divisible, every anisotropic term is even, and every contributing pure sign term is even. These exhaust critical grade six, proving evenness for all the stated codes and coherent choices. The joint construction's direct two-group elliptic congruence supplies the factor three and completes (2).

The author derived and read the complete proof: **PASS**. The finite coefficients in (4), (6), and (10) were independently evaluated by exact binomial arithmetic with `uv run python`; no extension choices were sampled. Existing physical audits establish the three projector normalizations, including the shifted self-label \((v,b)\). The single [independent entire-file review](../msg/modular-pauli-sign-code-six-parity-review-2026-10-07.md) passes all seventeen displays and the full stated scope. Three missing addition signs in (6) were corrected and that display read back; no mathematical correction remains. This closes the bounded current-free test family; it supplies no universal reduction to such a family and does not motivate an automatic continuation through more code parameters.
