# Research status

Started 2026-09-29. The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) have been read. The research objective remains a proof for every specified strongly rational holomorphic complex VOA, or an actual VOA counterexample satisfying all premises. No TMF lift is assumed.

## Exact target

Write

\[
Z_V(q)=q^{-n}\sum_{m\geq0}\dim V_mq^m,
\qquad D(n)=\frac{12}{\gcd(12,n)}.
\]

The target is \(D(n)\mid[q^0]Z_V\), equivalently \(12\mid n\dim V_n\). Its prime components are \(3\mid\dim V_n\) when \(3\nmid n\), \(4\mid\dim V_n\) when \(n\) is odd, and \(2\mid\dim V_n\) when \(n\equiv2\pmod4\). The case \(12\mid n\) is tautological.

## Parallel investigation

| Route | Assigned record | Question |
| --- | --- | --- |
| Modular arithmetic | `modular-route.md` | Which arithmetic facts follow from integral modular characters, and where does VOA realizability enter? |
| Intrinsic VOA structure | `voa-route.md` | Can trace identities or representation theory force the prime components? |
| Construction | `construction-route.md` | Which actual VOA families obey the target; can a valid construction violate it? |
| Literature audit | `literature-audit.md` | What is rigorously known for the exact class, especially at central charge 24? |
| Permutation operation | `permutation-route.md` | Can integrality of all symmetric-product characters constrain the seed constant term? |

Each route owns separate files. The research lead integrates and commits explicit paths in natural batches; another route's unfinished file is not included accidentally.

## Evidence rule

An integral, nonnegative modular function is a formal candidate, not an actual VOA. An assertion for physical CFTs is not automatically a theorem for the problem's VOA class. Conditional use of TMF must remain conditional. Finite coefficient checks verify implementations and examples, not the universal proposition.

Important derived claims require an independent proof audit before entering the canonical result. A final completion audit must cover the universal scope or every premise of an actual counterexample. The original conjecture is currently unresolved by this investigation.
