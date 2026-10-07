# Odd-group anomaly transfer under GSO regrouping

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read. The Markdown style skill is applied. This note proves an equality of actual finite-group anomaly classes, using two explicit common lattice subalgebras. It does not identify either class with a characteristic class or construct a String orientation.

## Result

Let \(H\) be a finite three-group and let \(\rho:H\to\operatorname{Spin}(48n)\), \(n\geq1\), be a real Spin representation. Write \(N=24n\). Its positive bosonic GSO extension is

\[
B(\rho)=V_{D_N^+},\qquad
D_d=\{x\in\mathbb Z^d:\textstyle\sum_i x_i\equiv0\pmod2\},\qquad
D_d^+=D_d\cup(D_d+s_d),\quad s_d=(1/2)^d.
\tag{1}
\]

The notation retains the actual action induced by the Spin lift. Choose an orientation-compatible invariant complex polarization of the real representation and an orthonormal monomial basis for its \(N\)-dimensional complex half. Thus

\[
h e_j=\lambda_j(h)e_{\pi_h(j)},\qquad |\lambda_j(h)|=1.
\tag{2}
\]

These choices exist: an odd group has no nontrivial real-type irreducible complex representation, so its nontrivial real summands admit complex structures; the trivial summand has even dimension. Every irreducible complex representation of a finite three-group is monomial, since the group is supersolvable. Its degree is odd, so conjugating one irreducible complex summand reverses the complex orientation if that adjustment is needed. The unitary induced models supply orthonormal monomial bases; an intertwiner can be made isometric by polar decomposition. The given Spin lift is not discarded. More generally, an odd-order inner action through Semispin has a unique lift through its central double cover, because \(H^2(H,C_2)=H^1(H,C_2)=0\).

Form the actual lattice VOA

\[
C(\rho)=V_{E_8}^{\otimes N},\qquad E_8=D_8^+,
\tag{3}
\]

whose factor indexed by \(j\) uses eight complex copies of the line \(\mathbb C e_j\). The permutation \(\pi_h\) permutes these factors, and the phase \(\lambda_j(h)\) acts in its factor by

\[
e^a\longmapsto\lambda_j(h)^{a_1+\cdots+a_8}e^a
\qquad(a\in E_8).
\tag{4}
\]

The exponent is an even integer on both cosets of \(D_8\) in \(E_8\). Consequently (4) is a well-defined circle action, with no choice of a square root. Together with the ordinary permutation of the bosonic VOA factors it gives an honest action of \(U(1)^N\rtimes S_N\), and hence of \(H\).

For the actual twisted-module associator anomaly \(\alpha(-,H)\in H^3(H,U(1))\), the result is

\[
\boxed{\alpha(C(\rho),H)=\alpha(B(8\rho),H)=8\alpha(B(\rho),H).}
\tag{5}
\]

No anomaly is assumed zero in this equality. If the supplied action on \(B(\rho)\) is anomaly-free, the action (3) is therefore anomaly-free as a proved consequence. Since multiplication by eight is invertible on \(H^3(H,U(1))\), a separate proof of \(\alpha(C(\rho),H)=8\lambda_\rho\) would imply \(\alpha(B(\rho),H)=\lambda_\rho\). That separate identification is not used here.

## Coprime common lattice lemma

We first prove the comparison used twice below. Let \(L,M\) be even unimodular positive-definite lattices in one rational quadratic space, let \(T=L\cap M\), and suppose

\[
I=L/T,\qquad J=M/T,
\qquad I\cong J\cong(C_2)^r.
\tag{6}
\]

Suppose the actual \(H\)-actions on \(V_L,V_M\) preserve the common conformal lattice VOA \(V_T\) and agree on it. Then

\[
\alpha(V_L,H)=\alpha(V_M,H).
\tag{7}
\]

The proof retains the actual extension algebras and the marking of the quotient group \(H\). It is stronger than an unmarked equivalence of two Drinfeld centers.

The subgroups \(I,J\) are complementary Lagrangians in \(T^*/T\): their intersection is zero, each has order \(2^r\), the discriminant group has order \(2^{2r}\), and the lattice pairing identifies each with the character group of the other. Put \(A=\widehat I\). The grading-character action on \(V_L\) is an actual faithful action, with \(V_L^A=V_T\). The second extension \(V_M\) is a full magnetic \(A\)-extension for a suitable coherent trivialization. In particular, \(\alpha(V_L,A)=0\). Indeed its extension algebra has only the vacuum in common with the electric support \(I\); the electric-part index formula in the [marked finite-group common-base theorem](../msg/literature-nonpointed-transfer-gate-2026-10-07.md#multiplier-from-branching-data) makes its subgroup the whole of \(A\), and its actual multiplication trivializes the restricted associator.

The action of \(H\) normalizes the grading group \(A\). Its intersection with that two-group is trivial, so

\[
G=A\rtimes H\leq\operatorname{Aut}(V_L),\qquad
V_L^G=(V_T)^H.
\tag{8}
\]

These fixed algebras are strongly rational by the solvable-group orbifold theorem. Write \(\omega=\alpha(V_L,G)\), and \(\gamma=\alpha(V_L,H)\). The Lyndon–Hochschild–Serre spectral sequence has terms \(H^p(H,H^q(A,U(1)))\). For \(q>0\) its coefficient group is two-primary, and its positive \(H\)-cohomology vanishes by averaging. The only possible contributions in total degree three are the quotient term and the invariant restriction to \(A\). Differentials between the two-primary restriction term and the three-primary quotient term vanish. Since the restriction of \(\omega\) to \(A\) is zero and the splitting makes inflation injective,

\[
[\omega]=\operatorname{inf}_{H}^{G}[\gamma].
\tag{9}
\]

Choose a representative of \(\omega\) equal to the inflation of a normalized representative \(\gamma\).

## Actual dualization and its marking

Use the natural orbifold equivalence of [Gannon–Riesen, Theorem 2.2 and Theorem 3.1](https://arxiv.org/html/2410.00809v1#S3.SS1), together with the full-algebra identifications already proved in the [common-base note](../msg/literature-nonpointed-transfer-gate-2026-10-07.md#residual-magnetic-normalization). The actual extension \(V_M\) over \((V_T)^H\) selects the module category for the subgroup \(A\) in \(\operatorname{Vec}_G^\omega\). Its stabilizer algebra is

\[
R=\mathbb C_\mu[A],\qquad r_a r_b=\mu(a,b)r_{ab},
\tag{10}
\]

for a two-cocycle \(\mu\) on \(A\). The subgroup is \(A\), rather than another unmarked subgroup: the electric part of the extension is precisely \(V_T\). Nonzero \(J\)-degrees have nonidentity magnetic \(A\)-degree by the perfect pairing with \(I\).

The dual fusion category of \(R\)-bimodules is the actual crossed category for \(V_M\) and its grading automorphisms together with \(H\). In particular it is pointed. The pointed-dual criterion in [Naidu, Theorem 3.4](https://arxiv.org/html/math/0605530#S3) says that \([\mu]\) is \(H\)-invariant. This also follows from the supplied honest \(H\)-action on the extension algebra. Since \(A\) is elementary abelian, \([\mu]\) has a representative with values in \(\{\pm1\}\), and \(H^2(A,U(1))\) has exponent two. Replacing that representative by the product of its \(H\)-translates gives a literally \(H\)-invariant representative in the same class, because \(|H|\) is odd. Replacing \(\mu\) by a cohomologous cocycle changes the algebra by an isomorphism, so this retains the actual extension.

Here is the required associator calculation. For \(h\in H\), let \(X_h\) have basis \(x_a\), \(a\in A\), with degree \((a,h)\in G\). Its left and right actions and its relative tensor-product map are

\[
\begin{aligned}
r_bx_a&=\mu(b,a)x_{ba},&
x_ar_b&=\mu(a,hb)x_{a(hb)},\\
X_h\otimes_R X_k&\longrightarrow X_{hk},&
x_a\otimes x_b&\longmapsto\mu(a,hb)x_{a(hb)}.
\end{aligned}
\tag{11}
\]

Here \(hb\) denotes the given action of \(h\) on \(A\), not multiplication in \(G\). The cocycle identity and literal \(H\)-invariance of \(\mu\) verify the module axioms and the balancing in (11). The ambient associator is one whenever one argument has degree in \(A\), because \(\gamma\) is normalized and inflated. For three maps in (11), the \(\mu\)-factors cancel by the same two identities. The remaining associator is exactly \(\gamma(h,k,l)\). Thus these invertible bimodules form a quotient-marked copy of \(\operatorname{Vec}_H^\gamma\). The sign is the original associator sign; when \(A=1\), this construction is the original category. This is also the split specialization of [Uribe, Corollary 3.8 and equations (3.3)–(3.4)](https://arxiv.org/html/1511.05522#S3.SS2).

The kernel over the identity coset is the actual quantum group

\[
A'=\operatorname{Aut}(V_M/V_T)=\widehat J\cong\widehat A.
\tag{12}
\]

Both the section \(h\mapsto X_h\) and the supplied actual \(H\)-action on \(V_M\) project to the same action on \(V_T\). The quotient marking is retained by the common electric algebra for \(V_T\) over \((V_T)^H\), or equivalently by the support coset \(Ah\) of a bimodule. Their difference is consequently an \(A'\)-valued one-cocycle. Since \(H^1(H,A')=0\), the sections are conjugate by an element of \(A'\). Conjugation transports the actual twisted-module tensor category and preserves its anomaly class. Its restriction to the supplied \(H\) therefore has class \([\gamma]\), proving (7). This comparison does not assume that \(H^3(H,U(1))\) vanishes.

If a representation has a kernel, apply the finite automorphism-group statements to its common faithful image and inflate the result back. The kernel of restriction from either endpoint to \(V_T\) is a two-group, so the three-group images agree.

## Column lattice

Regroup the eight copies of the complex space in (2) by original basis line. The big GSO lattice and the column lattice are

\[
L=D_{8N}^+,\qquad M=(D_8^+)^N,\qquad R_0=D_8^N.
\tag{13}
\]

They are actual conformal extensions of the same lattice VOA \(V_{R_0}\). The replicated fermion action preserves this subalgebra and agrees there with (4) and the ordinary block permutation. Indeed, every \(D_8\) block is in the even Neveu–Schwarz algebra, so block permutations introduce no super sign; their torus charges give exactly (4) on its integral momenta. A change of Spin lift cannot affect this restriction.

For completeness the replicated Spin lift itself exists without a new choice: the map \(U(N)\to SO(16N)\) given by eight copies lifts to Spin, since its map on the fundamental group is multiplication by eight followed by reduction modulo two. Its restriction to \(H\) agrees with eight copies of the supplied lift, because two lifts differ by a homomorphism \(H\to C_2\), which is trivial.

In \(R_0^*/R_0\), write \(v_j\) for the vector class and \(s_j\) for the spin class of block \(j\). The support of \(M\) is the span of the \(s_j\). The support of \(L\) is generated by the even sums of the \(v_j\) and \(s_1+\cdots+s_N\). Their intersection is precisely the latter spin line. Hence

\[
T=L\cap M=R_0\cup(R_0+s_{8N}),\qquad
L/T\cong M/T\cong(C_2)^{N-1}.
\tag{14}
\]

Both actions preserve \(V_T\). Their restrictions agree on \(V_{R_0}\), so their difference on \(V_T\) lies in \(\operatorname{Aut}(V_T/V_{R_0})=C_2\). This group is central under the two actions, and the difference is a homomorphism \(H\to C_2\); it is therefore trivial. The lemma applies to the actual actions and proves the first equality in (5).

## Row lattice

Tensor additivity alone concerns \(B(\rho)^{\otimes8}\), not the big GSO extension. To compare them, keep the eight original copies as rows. Their common lattice is \(D_N^8\), and their unimodular lattices are \((D_N^+)^8\) and \(D_{8N}^+\). The same glue calculation, now with eight blocks, gives

\[
T_{\mathrm{row}}=D_N^8\cup(D_N^8+s_{8N}),\qquad
(D_N^+)^8/T_{\mathrm{row}}
\cong D_{8N}^+/T_{\mathrm{row}}
\cong(C_2)^7.
\tag{15}
\]

The actual diagonal \(H\)-actions agree on the even fermion algebra \(V_{D_N}^{\otimes8}\). Both preserve its all-spin extension, and their difference there is again a homomorphism to \(C_2\), hence trivial. The common lattice lemma identifies their actual anomaly classes. The unique twisted module of a tensor product is the tensor product of the corresponding twisted modules, and its fusion associator is the product of the eight associators. Thus \(\alpha(B(\rho)^{\otimes8},H)=8\alpha(B(\rho),H)\), proving the second equality in (5).

## Combined three-primary conclusion

The independently reviewed [monomial anomaly theorem](monomial-three-group-anomaly.md) now computes the left side of (5) as \(8\lambda_\rho\). Since \(H^4(BH;\mathbb Z)\) is three-primary, multiplication by eight is an automorphism. Thus every finite three-group inner action on \(B=V_{D_{24n}^+}\), with its unique Spin lift \(\rho\), satisfies

\[
\boxed{\alpha(B,H)=\lambda_\rho\quad\text{in }H^4(BH;\mathbb Z).}
\tag{16}
\]

In particular, this action is anomaly-free if and only if the associated Spin bundle admits a String structure. This is an existence equivalence: no identification of a chosen coherent VOA trivialization with a chosen String structure or equality of their normalized trace functions is asserted.

There is a useful extension of scope. Write \(\kappa\in H^4(B\operatorname{Semispin}(48n);\mathbb Z)\) for the level class pulling back to \(\lambda\). It exists because the cocharacter lattice is \(D_{24n}^+\) and \(x\mapsto |x|^2/2\) is integral there; [Henriques, Theorem 6 and its naturality remark](https://arxiv.org/pdf/1602.02968#page=7) identifies these integral quadratic forms with degree-four classes. Let \(G\) be any finite compact inner group for which \(B^G\) is strongly rational, so that its actual anomaly is available. Restrict to a Sylow three-subgroup \(H\). Equation (16) identifies the restrictions of \(\alpha(B,G)\) and \(\kappa|_{BG}\). Restriction is injective on the three-primary part by transfer, since \([G:H]\) is prime to three. Therefore

\[
\alpha(B,G)_{(3)}=\kappa|_{BG,(3)}.
\tag{17}
\]

For finite solvable \(G\), fixed-point regularity supplies the stated premise. This corollary compares full three-primary classes, including classes invisible on cyclic subgroups. It establishes neither the two-primary anomaly comparison nor the critical-coefficient divisor.

## Scope and review

The construction is equivariant at the level of actual VOA inclusions and extension multiplication. It supplies both requested overlaps, of indices \(2^{N-1}\) and \(2^7\), and proves preservation of the odd-primary anomaly. It does not replace the actual Spin action by an orthogonal quotient, infer anomaly vanishing from cyclic restrictions, or assert a numerical divisibility result. The combined conclusion resolves the characteristic-class comparison at three; the absolute phase comparison remains separate.

The complete transfer proof passed author readback and one independent whole-file review. The review checked the first fifteen displays, the actual extension and quotient marking, the unchanged associator sign, coprime cohomology, the Spin lift and orientation, both lattice overlaps, and nonfaithful actions. It requested the explicit orthonormal-basis wording, which was added and read back; no mathematical correction was required. Research-lead integration read the complete transfer proof and independently reviewed the monomial theorem, then added (16)–(17) by multiplication by eight and Sylow transfer.
