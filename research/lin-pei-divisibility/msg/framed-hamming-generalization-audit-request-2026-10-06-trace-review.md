# All-octad Hamming reduction audit request

Please read the entire updated [canonical Hamming reduction](../work/framed-hamming-reduction.md) and independently audit the controlled change from multiplicity-one octads to arbitrary octads, together with its new arithmetic consequence. The mathematical remainder of the actual-sector and coordinate-identification argument is unchanged from your passed full-file review. Do not edit the target or commit. Save a uniquely named detailed reply in `msg/` and send only status plus path.

The current target SHA-256 is `d18877fa92751a605ec46a4c1da26bef5ee19c1e156cd85ddf79f141a6ac0197`.

The exact changes to check are:

* The hypothesis that the octad has multiplicity one is removed.
* The local algebra is now an actual $B=V_H$, where the passed [frame-rigidity completion](../work/frame-rigidity.md#removing-every-octad), citing Lam–Yamauchi Theorem 5.3, gives $D|_I\subset H=H^\perp\subset C_I$. No equality $H=C_I$ is asserted.
* For an actual outside constituent $X$, rationality of $B$ allows choosing one irreducible local full-support summand $H(1/16,\chi)$. The local multiplicity space may have several summands, and they are retained. Turning one such summand into an ordinary odd local coset still forces all of the actual irreducible $V_C$-sector $V^\beta$ to have new support zero.
* The arguments for scalar new tau actions on old sectors, exact zero-support algebra, automorphisms of $V_C$ only, literal code inclusion, and $\beta\cdot\delta=1$ then apply to this more general local algebra.
* At charge $24n$, the new actual support code $D'$ is properly contained in the old triply even code $D$. The passed [proper-supercode theorem](../work/code-nonmaximal-parity.md#result) therefore implies $6\mid\dim V_n$ for the same actual VOA whenever one of its frames has an octad. No twelve-divisibility or factor-four claim is made for odd $n$.

The independently obtained [integral-module coordinate proof](framed-hamming-code-inclusion-reply-2026-10-06-a.md) is linked as corroboration, and the Type II completion statement was rechecked directly in Lam–Yamauchi Theorem 5.3. Reuse passed source and multiplicity checks and do not run unrelated checker inventories. Give a full saved-file PASS or identify the precise remaining problem.
