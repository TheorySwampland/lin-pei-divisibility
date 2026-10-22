# The secondary trace of a Zhu relation

Status: two proposed arithmetic shortcuts are now excluded. The coefficientwise certificate in the [selected-cycle note](selected-kdv-cycle.md) would impose divisibility on lower grades and therefore cannot work universally. The uncorrected divided-boundary trace of a Zhu Bockstein class is not well-defined; actual accepted VOAs make its canonical ambiguity quotient lose the entire relevant prime component. A separate calculation fixes the conformal component of every current-free Zhu primitive to \(1/(12n)\). These results require cancellation or an additional correction cochain; they do not establish Lin–Pei integrality.

The [entry](../ENTRY.md) was reread in full. The previous circle transgression, the arithmetic of \(K\), and the [integral Zhu defect](integral-zhu-defect.md) are accepted inputs and are not re-audited here. The existing examples below test the new stronger premises; their constructions and character divisibility are not being checked again. The statements preserve the full nonunitary scope.

## A coefficientwise certificate affects lower grades

For any nonnegative grade \(m\), define its active shift set

\[
S_m=\{s:1\leq s\leq m,\ V_{m-s}\ne0\}.
\tag{1}
\]

Fix a field-level Zhu primitive in the quasiprimary coordinates of the preceding note:

\[
\omega=w+\sum_i\lambda_i
(T^{r_i}u_i)\circ(T^{t_i}v_i),
\qquad o(w)=0,
\tag{2}
\]

where \(u_i,v_i\) belong to a common mode-closed DVR model \(M\), and \(\lambda_i\) need not be integral. Write \(Q_i(s)\) for the explicit integer polynomial in [the transgression formula](selected-kdv-cycle.md#quasiprimary-coordinates). The same identity holds on every grade:

\[
m d_m=\sum_i\lambda_i\sum_{s\in S_m}
Q_i(s)\operatorname{Tr}_{V_m}(U_{i,s}V_{i,-s}).
\tag{3}
\]

All mixed traces in (3) are integral in the coefficient DVR \(A\).

**Transfer lemma.** If the coefficientwise certificate

\[
\lambda_iQ_i(s)/12\in A
\quad\text{for all }i\text{ and }s\in S_n
\tag{4}
\]

holds, then \(m d_m/12\in A\) for every grade \(m\) with \(S_m\subseteq S_n\).

This follows immediately by applying (4) to each term of (3). The primitive and the polynomial \(Q_i(s)\) do not depend on the grade on which the trace is taken. Thus the certificate does more than control the selected critical trace.

For every target, \(V_j\ne0\) for all \(j\geq2\): its vacuum Virasoro module contains the nonzero vector \(T^{j-2}\omega\). Hence

\[
\{1,\ldots,n-2\}\subseteq S_n.
\tag{5}
\]

Every \(m\leq n-2\) therefore satisfies the inclusion in the lemma. In particular, at \(n\geq4\), a certificate at both relevant primes would force

\[
\boxed{6\mid\dim V_2.}
\tag{6}
\]

That additional requirement is false for the specified VOA class. The accepted [one-dimensional weight-two construction](../../lin-pei-divisibility/work/one-dimensional-weight-two-voa.md#result) supplies an actual strongly rational holomorphic VOA with

\[
n=2^{10414},\qquad V_1=0,\qquad \dim V_2=1,
\tag{7}
\]

whose Lin–Pei divisibility was also established in the old unit. At a DVR above three, the certificate would imply \(2\dim V_2/12=1/6\in A\), which is impossible. Since \(3\nmid n\), this is precisely a prime where the original critical assertion is nontrivial.

Thus the coefficientwise certificate cannot be universal, regardless of which allowed local model or finite Zhu primitive is chosen. The exact transgression formulas remain valid, and the certificate remains sufficient when it happens to hold. A universal proof must use cancellation in the grade-dependent mixed traces, an explicitly selected energy contribution, or another refinement that does not impose all the lower-grade consequences.

## A fixed conformal component of the primitive

Assume now only that \(V_1=0\). The invariant form gives a canonical decomposition

\[
Q_2=V_2=\mathbb C\omega\oplus P_2,
\qquad P_2=\ker L(2)\cap V_2,
\qquad B(\omega,\omega)=\frac c2.
\tag{8}
\]

Expand the inputs of any finite Zhu primitive into quasiprimary translation strings. Project the weight-two quasiprimary factors onto the conformal line in (8). For \(r\geq1\), let \(\gamma_r\) be the resulting coefficient of \((T^r\omega)\circ\omega\) minus that of its reversed ordering. The remaining components may contain arbitrary non-Virasoro fields.

Then every primitive of \(\omega\) satisfies

\[
\boxed{\sum_{r\geq1}(-1)^{r+1}(4)_r\gamma_r
=\frac1{12n},}
\tag{9}
\]

where \((4)_r=4\cdot5\cdots(r+3)\), and the sum is finite.

**Proof.** Apply the balanced-mode operator identity to the vector \(\omega\in V_2\), and project its output onto \(\mathbb C\omega\). Shift one factors through \(V_1=0\); shifts greater than two vanish by the lower grading bound. Only shift two remains.

On the vacuum intermediate space, a quasiprimary state of weight greater than two has zero creation operator of shift two. A weight-two state in \(P_2\) contributes zero to the conformal projection, by orthogonality to \(\omega\). Thus only pairs of translation strings based on \(\omega\) remain. The coefficient at shift two vanishes if both derivative orders are positive or both are zero. For the surviving pair,

\[
Q_{2,2,r,0}(2)=2(-1)^{r+1}(4)_r,
\qquad
L(-2)L(2)\omega=\frac c2\omega.
\tag{10}
\]

Since \(L(0)\omega=2\omega\), the projected primitive identity is

\[
c\sum_{r\geq1}(-1)^{r+1}(4)_r\gamma_r=2.
\]

Substituting \(c=24n\) proves (9). ∎

This fixes the conformal component of a primitive independently of its other OPE terms. It is not an integrality assertion about the original circle coefficients: projection to quasiprimary and conformal components can itself introduce denominators. It says that those denominators cannot all disappear in these coordinates. The selected high-grade trace must still combine this component with the remaining channels.

More generally, if an integral torsion presentation has boundary \(D\omega\), its projected coefficient in (9) is \(D/(12n)\). Dividing the presentation by \(D\) restores the same \(1/(12n)\). Clearing the ordinary Zhu torsion relation therefore does not, by itself, remove this conformal normalization.

## The Bockstein ambiguity

Let \(A\) be a DVR of characteristic zero, with fraction field \(F\). Use the two-term circle presentation

\[
C_1\xrightarrow{d}M,
\qquad d(a\otimes b)=a\circ b,
\tag{11}
\]

with homogeneous first inputs understood, and with torsion-free modules. The argument below also applies to a larger complex containing these two terms. Put

\[
t_m(v)=\operatorname{Tr}_{V_m}o(v)\in A,
\qquad J_m=t_m(dC_1)\subseteq A.
\tag{12}
\]

The integral zero-mode action makes \(t_m\) an \(A\)-linear map. Since the circle products need not have zero physical trace, \(J_m\) is not assumed to vanish.

For a nonzero \(D\in A\), a reduced cycle \(\bar c\in\ker(d\bmod D)\) admits a lift \(c\in C_1\) with \(dc=Dv\). The connecting map sends it to the torsion Zhu class \([v]\). A proposed divided-boundary phase is

\[
\Phi_{D,m}(\bar c)=\frac{t_m(v)}{12}\pmod A.
\tag{13}
\]

Changing the lift of the identical reduced chain to \(c+Db\) changes its divided boundary to \(v+db\). Thus the change in the phase is exactly

\[
\boxed{\frac{t_m(db)}{12}\pmod A.}
\tag{14}
\]

This ambiguity is independent of \(D\). Every element of \(J_m/12\) occurs in this way. Consequently (13) is well-defined on reduced cycles if and only if

\[
\boxed{J_m\subseteq12A.}
\tag{15}
\]

Without (15), the smallest target that removes all these lift ambiguities is

\[
\boxed{
\frac{(1/12)A}{A+(1/12)J_m}
\cong\frac{A}{12A+J_m}.}
\tag{16}
\]

If \(J_m=\pi^rA\) and \(e=v_A(12)\), this target is \(A/\pi^{\min(e,r)}A\). In particular a unit boundary trace eliminates the whole selected prime component. Formula (16) is sharp, not merely an upper bound on the ambiguity.

Fixing the literal representative \(v=\omega\) avoids asking for invariance under changes by a Zhu boundary, but then (13) is just \(m d_m/12\) by definition. The torsion presentation has not proved that number integral. A homological secondary pairing requires the representative independence that (14) tests.

## Actual loss of the prime-three component

The inherited [divided-trace countertest](../../lin-pei-divisibility/work/divided-virasoro-trace.md#grade-two-calculation) uses an actual target with

\[
c=48,\qquad n=2,\qquad d_1=497,\qquad d_2=210000.
\tag{17}
\]

Its critical dimension satisfies Lin–Pei. For any of the conformal mode-closed models in use, \(T\omega\) and \(\omega\) are integral states. The established circle identity gives

\[
t_2\bigl((T\omega)\circ\omega\bigr)
=4d_1+4c=2180.
\tag{18}
\]

At any DVR above three, this is a unit. Therefore \(J_2=A\), and the target (16) is zero. The single lift change generated by \(b=(T\omega)\otimes\omega\) changes (13) by

\[
\frac{2180}{12}=\frac{545}{3}\pmod A,
\tag{19}
\]

which already generates the full rational order-three phase. The uncorrected Bockstein trace fails even on a fixed reduced chain. Quotienting out its ambiguity destroys the entire modulo-three information that a proof would need to retain.

## Actual loss of the prime-two component

A similarly small calculation applies to the standard integral lattice VOA for \(E_8^{\oplus3}\), whose existence and integral coordinate structure are inherited from the [coordinate-hull record](../../lin-pei-divisibility/work/coordinate-hull-cofiniteness-boundary.md#construction). Here \(c=24\), \(n=1\), and \(d_1=744\). Choose lattice vectors \(u,v\) with \((u,v)=-1\), and denote their weight-one Heisenberg states by the same letters. They and their divided translations lie in the standard integral form.

Take

\[
a=\frac{T^2u}{2},\qquad b=v.
\tag{20}
\]

The quasiprimary coefficient formula with \(h=k=1\), \(r=2\), \(t=0\), divided by two, gives coefficient \(-3s^2\). At grade one only \(s=1\) contributes. Its mixed operator is \(u_{-1}v_1\), which factors through the vacuum and has trace \((v,u)=-1\). Therefore

\[
\boxed{t_1(a\circ b)=3.}
\tag{21}
\]

This is a unit at two. Hence \(J_1=A\), and (16) is again zero. The corresponding phase ambiguity is \(3/12=1/4\), the entire rational two-primary obstruction at \(n=1\). These are countertests of the proposed secondary construction, not additional family evidence for the original conjecture.

## The correction still required

The elementary Bockstein map to the torsion Zhu class is canonical. The divided trace (13) is not: physical traces do not annihilate circle boundaries with the required divisibility. Passing to (16) simply induces \(t_m/12\) on a quotient of the ordinary Zhu cokernel and can erase the desired detector completely.

A genuine linking construction would need an integral cochain \(f:C_1\to A\), with \(f(\ker d)\subseteq DA\) for the chosen \(D\), so that \(f(c)/D\pmod A\) is independent of the primitive. Vanishing on actual cycles is a sufficient condition for all \(D\). Taking \(f=t_m\circ d/12\) is exactly the failed choice (15): it vanishes on cycles but need not be integral on chains. An additional OPE or geometric correction would have to cancel (14) while preserving the desired selected value, without quotienting out the whole prime component. No such correction is constructed here.

The coefficientwise route is now excluded as a universal solution, while the exact balanced-mode identity remains available for grade-dependent cancellation. The fixed conformal normalization (9) and the boundary-trace ideal (12) identify two concrete contributions that any successful selected trace refinement must handle. The Lin–Pei proposition remains unresolved.

The [selected Ward continuation](selected-trace-correction.md) now constructs an integral elliptic correction that cancels (14), but also cancels the desired value itself. It classifies the remaining linear correction by an additional integral cochain with specified cycle periods. The [enlarged integral Zhu presentation](higher-zhu-relative-trace.md) changes the circle quotient's torsion; its divided-translation relations have zero physical zero modes, while its additional generalized circles can only enlarge the boundary-trace ideal. Thus the ambiguity obstruction here is not removed merely by changing to that presentation.
