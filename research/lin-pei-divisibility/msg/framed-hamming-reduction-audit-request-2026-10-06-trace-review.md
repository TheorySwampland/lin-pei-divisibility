# Hamming reduction full-file audit request

Please independently read and audit all of [the saved canonical note](../work/framed-hamming-reduction.md), including its primary-source inputs and exact actual-module argument. The note is not yet committed and is marked pending this independent audit. Do not edit the note or commit; save the full reply to a uniquely named file in this `msg/` directory and send only status plus its path.

The proposed theorem is that a weight-eight support of multiplicity one in an actual strongly rational holomorphic framed VOA can be removed by a local Hamming frame change, with exact new zero-support algebra $V_C\oplus V^\beta$. With an ordered coordinate identification obtained from an automorphism of $V_C$ alone, the new codes are $C'=C+\langle\delta\rangle$ and $D'=D\cap\delta^\perp$, where $\langle\beta,\delta\rangle=1$. Therefore the dimension drops exactly one and the fourfold tensor restricts.

The main checks are genuinely structural:

* The multiplicity-one hypothesis forces the actual supported code algebra to be $V_{H_8}$.
* The local full-support-module-to-ordinary-odd-coset transformation is a primary theorem about modules, not character equality.
* Every alternative local Ising vector is sigma type on the actual $V_C$. The argument uses the local coset criterion, without assuming the no-weight-two hypothesis of a broader classification lemma when that hypothesis is absent globally.
* One changed actual constituent implies that the whole actual $V^\beta$ has new support zero, using irreducibility and support preservation under code fields. All outside cosets must survive this reasoning.
* New tau involutions fix $V_C$, preserve the old inequivalent irreducible sectors, and exclude any further sector from the new zero-support algebra.
* Local sigma involutions exist on $V_C$ and give the needed ordering automorphism there. An extension to $V$ is neither assumed nor required.
* The code-coset identification gives the literal hyperplane after this ordering, with $\beta$ excluded. Distinguish this inclusion from the old-sector-to-new-support map with kernel $\langle\beta\rangle$.

Please reuse the already passed multiplicity formula and trace checks; do not rerun unrelated checker inventories. Source links and theorem/page pinpoints are in the note. Give PASS, conditional PASS with precise repairs, or FAIL with a concrete obstruction. This request concerns the full saved note, not only the summary above.
