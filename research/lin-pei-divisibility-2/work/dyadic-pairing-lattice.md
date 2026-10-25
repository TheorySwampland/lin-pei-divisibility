# Dyadic pairing lattice

Continuation: [paired character spectral integrality](paired-character-spectral-integrality.md) constructs joint pointwise character/elliptic lattices, and [paired character order](paired-character-order.md) supplies a canonical arithmetic normalization with an exact finite certificate-descent defect. These replace bare lattice existence as a missing premise; useful residual blocks and the selected arithmetic compatibility remain necessary for the congruences below.

Research date: 2026-10-25. The [entry](../ENTRY.md) was read in full. This note supplies two new modulus-four relations among pairing extensions over an already supplied actual conformal base. The first uses every regular summand of the residual elliptic representation and requires no classification of the remaining integral lattice. The second gives a smaller rectangular relation when that lattice has a specified stable decomposition into character lines and augmentation ideals. Both retain the ideal \(4R\), including at a ramified prime above two. Neither constructs a common base for an arbitrary VOA, produces the required integral character lattice, or controls the other endpoint values.

## Actual base and arithmetic premise

Use the actual-base and endpoint scope of [nonunitary rectangular transfer](nonunitary-rectangular-transfer.md). Thus \(U\) is strongly rational of CFT type, \(U\subset V\) is an actual conformal inclusion into an eligible strongly rational holomorphic CFT-type VOA of central charge \(24n\), and a specified ribbon equivalence gives

\[
\operatorname{Rep}(U)\simeq
\mathcal C^{\boxtimes m}\boxtimes
(\mathcal C^{\mathrm{rev}})^{\boxtimes m}.
\tag{1}
\]

The canonical pairing algebra for every \(\pi\in S_m\) is realized by an eligible holomorphic CFT-type extension \(V_\pi\supset U\), using the author completion theorem in that note. Equivalently, one may assume these actual endpoints directly. Their branching rows are denoted \(a_\pi\). No VOA-unitarity hypothesis is introduced here, and the author completion theorem retains its recorded evidence status.

Let \(K\) be a number field, \(\mathfrak p\mid2\), and

\[
R=(\mathcal O_K)_{\mathfrak p},\qquad
B=R/4R,\qquad k=R/\mathfrak pR.
\tag{2}
\]

Retain an explicit integral-character premise: the actual finite-image character representation \(\sigma\), in the specified simple-module character basis, has matrices in \(\operatorname{GL}_N(R)\). The ordinary character column \(f\) has its actual integral Fourier coefficients. Assume a compatible identification over the full ring \(B\), not just its residue field,

\[
\begin{aligned}
B^N&\simeq\operatorname{End}_B(H^{\otimes m}),\\
\sigma(S)\bmod4&=\operatorname{Ad}_{T^{\otimes m}},\\
a_\pi(Z)\bmod4&=\operatorname{Tr}(P_\pi Z),
\end{aligned}
\qquad T^4=1,
\tag{3}
\]

where \(H\) is finite free over \(B\). Scalar normalization of a categorical factor cancels in conjugation; nevertheless, the existence of the compatible lattice and the order-four operator in (3) is a premise. An arbitrary stable lattice for the finite complex representation does not automatically retain these branching tensors.

**Full-ideal elliptic descent.** If integral coefficients \(c_\pi\) satisfy

\[
\sum_\pi c_\pi a_\pi
\in\operatorname{row}_R(\sigma(S)-1)+4R^N,
\tag{4}
\]

then

\[
\boxed{\sum_\pi c_\pi\dim(V_\pi)_n\equiv0\pmod4.}
\tag{5}
\]

Here the full ideal \(4R\) matters. A row certificate only modulo \(\mathfrak p\) would ordinarily give parity.

To prove (5), apply the finite-orbit argument from [structural transfer](structural-transfer.md#one-prime-arithmetic-descent): every character entry is integral over \(R[j]\). Evaluating at \(i\), where \(j(i)=1728\), makes every entry of \(f(i)\) integral over \(R\). Let \(\widetilde R\) be the integral closure of \(R\) in a finite extension containing these values. Since \(\sigma(S)f(i)=f(i)\), equation (4) gives

\[
x:=\sum_\pi c_\pi Z_{V_\pi}(i)
=\sum_\pi c_\pi P_{V_\pi}(1728)
\in4\widetilde R.
\tag{6}
\]

The number \(x\) is an ordinary integer. Thus \(x/4\in K\) is integral over the integrally closed ring \(R\), so \(x/4\in R\). Because \(\mathfrak p\mid2\), this implies \(4\mid x\) in \(\mathbb Z\), whether or not \(\mathfrak p\) is ramified. Finally, the inherited identity \(\dim(V_\pi)_n\equiv P_{V_\pi}(0)\pmod{24}\), together with \(1728\equiv0\pmod4\), identifies (6) with (5).

## Projective norm at modulus four

Put \(A=B[C_4]\), with generator \(g\). Work with \(A\)-modules that are finite free over \(B\), modulo equivariant maps factoring through a finite projective \(A\)-module. This quotient is a symmetric tensor category: tensoring an \(A\)-free module with any \(B\)-free module, with diagonal group action, gives an \(A\)-free module. Explicitly, \(g^r\otimes v\mapsto g^r\otimes g^{-r}v\) moves the action to the first factor. Direct summands give the projective case.

Let \(F\) be such a module, and write \(D=\operatorname{Ad}_{g|F}\) on its endomorphisms. Every equivariant endomorphism factoring through a projective is a conjugation norm

\[
N_4(h)=h+D(h)+D^2(h)+D^3(h).
\tag{7}
\]

For a factorization through \(A\otimes_B L\), write the map into this free module using its identity coefficient \(u:F\to L\), and the map out using \(v:L\to F\). Their composite is \(\sum_{r=0}^3g^r(vu)g^{-r}\). A projective is a summand of a free module, which proves the claim.

The integral polynomial identity

\[
1+t+t^2+t^3=(t-1)(t^2+2t+3)+4
\tag{8}
\]

therefore gives

\[
\boxed{N_4(h)\in\operatorname{im}(D-1)
\quad\text{over }B=R/4R.}
\tag{9}
\]

This is the mechanism preserving the second dyadic bit. It uses the order-four norm over \(B\), rather than an order-two norm after residue-field reduction. The ordinary trace pairing on \(\operatorname{End}_B(F)\) is perfect. It converts (9) into a row certificate for \(\sigma(S)-1\) under (3); inverse conjugation has the same difference image.

## Generic exterior relation

Write the residual Jordan decomposition as

\[
\overline H
=J_1^{a_1}\oplus J_2^{a_2}\oplus J_3^{a_3}\oplus J_4^{a_4},
\qquad
r=a_1+2a_2+3a_3.
\tag{10}
\]

Here the bar means reduction modulo the maximal ideal of \(B\), and \(J_s\) is the size-\(s\) unipotent block for \(T\). Since \(T^4=1\), these are all possibilities.

Every displayed \(J_4\) summand lifts to an \(A\)-free summand of the full \(B\)-lattice. To see this, lift cyclic generators of the \(J_4\) blocks. Their four-element orbits give an equivariant map

\[
\phi:A^{a_4}\longrightarrow H
\tag{11}
\]

whose images are linearly independent modulo the maximal ideal. These vectors extend to a \(B\)-basis of \(H\), so (11) is a \(B\)-split injection. For each copy of \(A\), extend its identity-coefficient functional to a \(B\)-linear functional \(\lambda_j:H\to B\). Then

\[
\psi_j(h)=\sum_{s=0}^3\lambda_j(T^{-s}h)g^s
\tag{12}
\]

is equivariant and restricts to the identity on that copy, and to zero on the others. Consequently

\[
H=H_0\oplus A^{a_4},\qquad \operatorname{rank}_B H_0=r.
\tag{13}
\]

This argument works for ramified \(R\); it does not identify reduction modulo \(2R\) with reduction modulo \(\mathfrak p\).

Set \(d=r+1\), and assume that the supplied base has \(m\ge d\). On the first \(d\) tensor positions take the raw alternating operator

\[
\operatorname{Alt}_d=\sum_{\pi\in S_d}\operatorname{sgn}(\pi)P_\pi.
\tag{14}
\]

The decomposition (13) gives

\[
H^{\otimes d}=H_0^{\otimes d}\oplus Q,
\tag{15}
\]

where \(Q\) is the sum of the tensor summands containing at least one \(A\)-free factor. Hence \(Q\) is projective. Both summands in (15) are invariant under tensor permutations. The operator (14) vanishes on \(H_0^{\otimes d}\), because \(d>\operatorname{rank}H_0\). This is the raw integral alternating identity; no division by \(d!\) is used. Thus (14) factors through \(Q\). Tensoring with the remaining positions preserves this factorization through a projective.

Equations (9), (3), and (5) prove the new uniform relation

\[
\boxed{
\sum_{\pi\in S_{r+1}}\operatorname{sgn}(\pi)
\dim(V_\pi)_n\equiv0\pmod4.
}
\tag{16}
\]

Every permutation fixes the other \(m-r-1\) positions. The identity coefficient is one. If \(r=0\), this says that the identity-pairing endpoint itself has its critical dimension divisible by four. If \(a_4>0\), the degree \(r+1\) is strictly smaller than the automatic exterior-vanishing degree \(\operatorname{rank}H+1\), so the operator need not vanish before the stable quotient. If \(a_4=0\), this particular relation is only the ordinary rank relation and supplies no new arithmetic information.

## Augmentation ideal as an odd line

There is a stronger Schur relation under a more specific integral-lattice premise. Let

\[
I=\ker(\varepsilon:A\to B),\qquad N=1+g+g^2+g^3.
\tag{17}
\]

The \(B\)-free module \(I\) has rank three. Tensor the augmentation sequence with \(I\), and compare it with the cyclic periodic sequence:

\[
\begin{aligned}
0&\longrightarrow I^{\otimes2}\longrightarrow A\otimes_B I
\longrightarrow I\longrightarrow0,\\
0&\longrightarrow B\xrightarrow{\,N\,}A
\xrightarrow{\,g-1\,}I\longrightarrow0.
\end{aligned}
\tag{18}
\]

Both sequences are exact and split as sequences of \(B\)-modules. The middle modules are \(A\)-free, with \(A\otimes_B I\simeq A^3\) for the diagonal action. Schanuel's elementary kernel comparison gives

\[
I^{\otimes2}\oplus A\simeq B\oplus A^3.
\tag{19}
\]

Thus \(I\) is invertible in the stable tensor category, and \(I^{\otimes2}\simeq B\) there.

The sign of its self-interchange must be retained over \(B\). Ordinary \(B\)-linear trace vanishes on every projective-factor equivariant endomorphism: move the two factors around the trace to obtain an endomorphism of a free \(A\)-module, whose trace is four times its diagonal identity coefficients. Also,

\[
\underline{\operatorname{End}}_A(B)=B,
\tag{20}
\]

because an equivariant composite \(B\to A\to B\) is multiplication by a multiple of four, hence zero. Equations (19) and (20) make the flip \(\tau:I\otimes I\to I\otimes I\) a scalar \(u\) in the stable category. Taking traces of \(\tau-u\operatorname{id}\), which factors through a projective, gives

\[
3=\operatorname{Tr}(\tau)
=u\operatorname{rank}(I^{\otimes2})=9u,
\qquad u=-1\text{ in }B.
\tag{21}
\]

Hence \(I\) is an odd invertible object, with its full sign visible modulo four. A rank-one character module \(L_\chi\) is even, and every twist \(I\otimes L_\chi\) is odd. No division by two, invariant positive form, or Hermitian structure enters this conclusion.

Suppose the actual lattice in (3) has a stable decomposition

\[
H\simeq_{\mathrm{st}}
\bigoplus_{u=1}^{a}L_{\chi_u}
\ \oplus\
\bigoplus_{v=1}^{b}(I\otimes L_{\psi_v}).
\tag{22}
\]

A direct decomposition with additional projective summands is sufficient. The characters can differ; their values are units in \(B\) with fourth power one. Residual \(J_1/J_3\) multiplicities alone are not being used to assert (22).

Let \(d=(a+1)(b+1)\le m\), and form the raw Young element for the rectangle with \(a+1\) rows and \(b+1\) columns:

\[
Y_{a,b}=
\left(\sum_{r\in\mathcal R}r\right)
\left(\sum_{s\in\mathcal K}\operatorname{sgn}(s)s\right)
=\sum_{\pi\in S_d}c_\pi\pi.
\tag{23}
\]

It vanishes on \(H^{\otimes d}\) in the stable category. One can reduce this statement directly to the integral super Young identity already used in [structural transfer](structural-transfer.md#stable-super-vector-space). Expand the tensor power by words in the summands of (22), and choose a sorting permutation for each word. For a fixed color multiplicity, these permutations identify the sum of the word objects with a direct sum of copies of one fixed sorted object. A permutation between two word objects then becomes a permutation stabilizing the sorted word. Its stabilizer is the product of symmetric groups permuting repeated, contiguous copies of each color. By (21), those generators act with the usual Koszul sign: plus for an even color and minus for an odd color. Every matrix block of (23) is therefore the same integral scalar sum as the corresponding block on the ordinary free supermodule of dimension \(a|b\), acting on the fixed sorted object. The rectangular super Young identity is zero integrally, so it remains zero here.

This permutation argument uses the coherence of the existing symmetric tensor category, and never chooses an isomorphism \(I^{\otimes2}\to B\) inside a longer tensor word. It therefore needs neither a coherence assertion for such a chosen isomorphism nor an identification of the entire stable category with super vector spaces.

Consequently \(Y_{a,b}(P)\) factors through a projective, and the same norm and elliptic descent give

\[
\boxed{
\sum_{\pi\in S_d}c_\pi\dim(V_\pi)_n\equiv0\pmod4.
}
\tag{24}
\]

The coefficients are in \(\{0,1,-1\}\), with \(c_{\mathrm{id}}=1\), since the row and column groups intersect trivially. For example, if the specified stable lattice consists of one odd line, \(a=0,b=1\), the relation is

\[
\dim(V_{\mathrm{id}})_n+\dim(V_{(12)})_n\equiv0\pmod4.
\tag{25}
\]

This is a conditional illustration of the representation mechanism, not the assertion that a particular modular category or VOA realizes that lattice.

## Order-two obstruction and remaining gap

The distinction between a genuine \(C_4\)-norm and a parity certificate is essential. Let \(H=B[C_2]\), inflated to \(C_4\), and let \(T\) exchange its two standard basis vectors. Modulo two,

\[
\operatorname{id}_H
=\operatorname{diag}(1,0)+T\operatorname{diag}(1,0)T^{-1}
\in\operatorname{im}(\operatorname{Ad}_T-1).
\tag{26}
\]

Modulo four the identity is not a row difference: its trace is two. Moreover, no tensor power repairs this. For \(F=H^{\otimes q}\), the simultaneous exchange partitions the tensor basis into two-element orbits. Projection \(e\) onto any such orbit commutes with \(T^{\otimes q}\), and

\[
\operatorname{Tr}(e\operatorname{id}_F)=2,
\qquad
\operatorname{Tr}(e(\operatorname{Ad}_{T^{\otimes q}}-1)X)=0.
\tag{27}
\]

Thus \(\operatorname{id}_F\) never lies in that difference image over \(B\). This excludes blindly tensoring a parity row certificate into a modulus-four certificate. It also explains why the \(J_2\) summands in (10) cannot simply be counted as projective or as the odd lines of (22). This is an algebraic method obstruction, not a counterexample to Lin–Pei or a claimed actual categorical realization.

The new conclusions are (16), valid for every supplied paired \(C_4\)-lattice, and (24), valid under its stronger stable decomposition. Their use for Lin–Pei still requires an actual common base with sufficiently many factors, the full modulus-four compatibility (3), and control of the other endpoints. The existence of every pairing extension does not identify the target with the identity pairing and does not force the other terms to vanish. At odd \(n\), these relations can transfer precisely the missing factor four once those inputs are supplied; they do not supply them universally. No family scan, status-file edit, or independent proof audit was performed.
