# D16 higher-neighbor whole-proof review

Reviewer: Lacia, geometry. Date: 2026-10-07. The full [entry](../ENTRY.md), the frozen [neighbor bridge and cross correction](2026-10-06-d16-neighbor-bridge-obstruction.md), all seventeen numbered displays of the new [higher-neighbor proof](2026-10-07-d16-higher-neighbor-incidence.md), and all sixteen displays of the [all-split incidence proof](2026-10-07-d16-all-neighbor-incidence.md) were read in full. The Markdown style skill is applied.

**Verdict: PASS without a mathematical correction.** Both records prove their exact actual-lattice identities and their carefully limited incidence obstruction. They do not prove the remaining critical singular parity, and neither promotes a multiplicity argument into an actual counterexample.

## Actual higher neighbor

For a totally singular \(T\subset E_1\), the marking space \(T\perp\bar\iota T\) is totally singular and has dimension \(2t\). The successive lift construction is valid. At its \(k\)-th step, the classes \(w_k,w_j,\bar\iota w_j\) for \(j<k\) are independent. Unimodularity therefore permits simultaneous prescription of their pairings with the correcting vector. The norm correction changes the squared norm by \(4(x,u)+4u^2\), with the second term divisible by eight. The two off-diagonal corrections give the required divisibility by four; skew-adjointness supplies the minus sign in the imaginary pairing, harmless modulo two. The missing diagonal imaginary condition is the exact identity \((z,\iota z)=0\).

All added half-vectors consequently have even squared norm and integral pairings. Their nontrivial parity combinations cannot already lie in \(J\), by independence of the marking classes. The common kernel and the new extension each have index \(2^{2t}\), and their determinant calculation proves actual unimodularity. The kernel and the new half-vector span are preserved by the same fourvolution. No lift of a finite isometry to an unspecified global lattice is assumed.

For \(M_T=2J+2J^{(T)}\), both quotients have \(2^{2t}\) elements. The second quotient is represented by vectors \(2y\), so its quadratic and bilinear forms vanish modulo two. The condition \(\lambda\in J_K\) places both decompositions in the common lattice. Equation (11) of the source is therefore a literal partition of the same coset \(\lambda+M_T\), establishing the full theta transfer.

## Block and line normalization

The functional \(\ell_a\) and its kernel are unchanged by translation inside the relevant block, since the marking space is totally singular. The same translation preserves \(q(a)=0\) and \(b(v,a)=1\). Every stratum is thus partitioned by the claimed affine blocks. This remains valid when the marking space contains \(v\); in that case its zero-functional stratum is empty.

The two rectangle orientations are disjoint: their first components have respectively pairing one and zero with \(v\). Their labels are nonzero and singular. Each rectangle union, and separately each cross-label union, is preserved by the finite fourvolution; every actual nonzero vector has a free four-element orbit. Thus both quarter-normalizations are integral even-index theta forms. Expanding their difference leaves exactly the two exchanged block rows, proving the factor one half in (14).

Each cross label uniquely determines its pair \((a,w)\). Consequently the block transfer and the sum over all lines have exactly the same correction \(\mathcal C_W\), with no unrecorded multiplicity. The number of nonzero vectors in \(\ker\ell_a\) is \(2^d-1\) or \(2^{d-1}-1\), both odd for \(d\ge2\). Subtracting the two exact identities gives the stated even difference of neighbor-row sums. Integral basis saturation carries this coefficientwise congruence to the critical homogeneous coefficient.

The explicit four-dimensional marking example also passes. Every nonzero binary linear function on sixteen coordinate positions has weight eight, and distinct supports intersect in four positions. The integer correction between ordinary and binary addition is twice an even-weight vector of \(D_{16}\). The marking map is therefore linear and injective into the finite quadratic space. The actual neighbor indices are indeed \(256\) and \(64\), while the incidence degrees remain \(15\) and \(7\).

## All split markings

The half-spinor sign-set parametrization exhausts \(S\), with global complementation as its only identification. For an eight-element support, changing one sign changes the marking by \(v\), while support complementation preserves the lift bit. This gives exactly \(\binom{16}{8}=12870\) distinct split markings. Every one is carried to the explicit split marking by an even signed permutation. Conversely the frozen half-integral obstruction excludes half-integral markings; support sizes zero and four retain root components of rank greater than eight, and hence cannot give \(E_8^2\). This proves the exhaustive classification used in the averaging.

The pairing formula \(b(a_T,w(I,\epsilon))=|T\cap I|+\epsilon\) follows directly from the coordinate inner product. For each support partition there is exactly one incident lift bit. The degree is therefore \(6435\), and each marking has \(8192\) incident vertices and \(4096\) unordered edges. The two total counts in the record follow. The edge identity then gives the exact coefficient \(6435\beta_S\). Each oriented cross label occurs once, and its exchanged orientation is disjoint, so the resulting division by four counts each actual fourvolution orbit once. Reindexing by ordered endpoints doubles the target as well and gives no additional divisibility after justified division.

The two-marking matching uses the two complementary incidence halves for \(w,w+v\). Each selected translation preserves its half and has no fixed point. It is therefore an exact perfect matching using two actual neighbors. Summing these matchings over the \(6435\) marking pairs recovers the all-marking identity.

## Rectangle and finite operator

For the explicit split marking, orthogonality selects even sign parity in both coordinate blocks. Each block is an \(E_8\) half-root. The independent antipodal identifications in the two blocks identify exactly the two endpoints of an edge. This proves the bijection with the \(64\times64\) anisotropic rectangle, including its cardinality. Adding the neighbor marking \((r,r)\) gives the corresponding singular rectangle. The exact local theta identity agrees with the full \(D_{16}^{+}\) singular coset formula, including the coefficient \(256B^4\).

The endpoint sign-set action is correctly distinguished from addition of labels in \(U/2U\). Its translation group has exponent two, and the all-marking graph has the stated \(6435\) translations. In characteristic two, the mixed terms in the square of the adjacency operator cancel, while each diagonal term is the identity. Thus its square is the identity. This proves a statement about arbitrary finite parity data; it supplies no missing property of the actual critical theta data.

## Scope and saved-file read

The new work establishes actual equivariant higher neighbors, an exact equality of the cross corrections for block and line transfer, a two-neighbor matching, and the complete all-split incidence normalization. Its obstruction is limited to obtaining an extra factor two from these incidence multiplicities alone. The subsequently completed [Boolean moment theorem](../work/order-eight-even-d16-pair.md) supplies an additional identity among actual signed theta coefficients and proves the critical parity. This changes no incidence identity reviewed here.

The reviewer derived the normalization and lift checks independently, read both complete saved proofs, and then read this complete saved review. No experiment, coefficient survey, or frozen-script rerun was performed. Final whole-proof review: **PASS**.
