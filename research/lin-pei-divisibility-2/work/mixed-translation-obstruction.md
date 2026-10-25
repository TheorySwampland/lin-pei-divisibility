# Mixed translation obstruction

Author derivation, 2026-10-25, continuing from commit ad4ed3f. The [entry](../ENTRY.md) and current next step were read in full. The explicit mixed-completion state defines an actual class of exact order three in the projected carrier modulo all divided translation relations. Its weight-seven vacuum trace detects that class. Consequently no finite rational translation column can repair this candidate into the actual relation lattice, even if arbitrary rational coefficients are permitted in the repair.

The inputs are the [mixed candidate](mixed-stress-completion.md), [actual low-grade lattice](low-grade-vacuum-lattice.md), [vacuum compression identity](vacuum-verma-compression.md), and [translation quotient](completed-translation-invariant.md). The [exact certificate](mixed-translation-trace.py) evaluates this one fixed candidate in physical vacuum grades two through seven. It is a targeted state calculation, not a family scan or an independent review.

## An integral trace on every input weight

Retain the standing DVR above three, \(3\nmid n\), \(c=24n\), \(V_2=F\omega\), and

\[
I=A\cap3U,\qquad C=L\cap3U,\qquad
\mathcal K=\pi(A+C)_{>0},\qquad
\mathcal U=(\pi U)_{>0}.
\tag{1}
\]

Let \(\mathcal W\) be the vacuum Virasoro summand and \(\mathcal B_c\subseteq A\cap\mathcal W\) its actual coordinate-generated algebra. For a physical degree \(d\), define

\[
\tau_d(a)=\operatorname{Tr}_{\mathcal W_d}o(a).
\tag{2}
\]

The argument of \(\tau_d\) may have any finite conformal support; the physical trace degree \(d\) is a separate index.

The accepted low-grade theorem gives

\[
\mathcal K[d]=(\mathcal B_c)_d
\qquad(2\le d\le7).
\tag{3}
\]

This includes the divided coordinate basis in grades six and seven. Equation (3) supplies an integral trace on all projected input labels:

\[
\boxed{\tau_d(\mathcal K)\subseteq S\qquad(2\le d\le7).}
\tag{4}
\]

Indeed, an \(A\)-label sends each actual row of \((\mathcal B_c)_d\) into \(A_d\). A \(C\)-label sends it into \(C_d\), by opposite skew symmetry, the actual \(A\)-module structure of \(C\), and the supplied divided translations. The exact rational compression identity is

\[
\pi\,o(a)|_{\mathcal W_d}=o(\pi a)|_{\mathcal W_d}.
\tag{5}
\]

Projection of either output therefore belongs to \(\mathcal K[d]=(\mathcal B_c)_d\). In an \(S\)-basis of this lattice the compressed matrix is integral, proving (4). No square-root rescaling or integral splitting of the full target space is assumed. The equality (3), rather than a statement about all physical grades, is what permits the trace test used here.

## Exact translation invariance

Put \(H=T+L_0\). For homogeneous \(a\) of weight \(b\), the state-field derivative identity gives

\[
o(Ta)=-b\,o(a),\qquad o(L_0a)=b\,o(a).
\tag{6}
\]

Thus

\[
\boxed{\tau_d(Ha)=0}
\tag{7}
\]

over \(F\), including on arbitrary rational inputs. More generally, every divided translation relation has exactly zero ordinary zero mode:

\[
o\!\left(T^{[j]}a-(-1)^j\binom{b+j-1}{j}a\right)=0.
\tag{8}
\]

These are exact identities, not invariance only after reduction by an integral lattice. Consequently \(\tau_d\pmod S\) defines a character on the actual projected carrier \(\mathcal U/\mathcal K\), and on its quotient by all finite supplied divided translation relations, whenever (4) holds.

## The fixed mixed state

Use the finite rational input \(q\) displayed in [the mixed-completion calculation](mixed-stress-completion.md#a-finite-mixed-input). It is supported in weights two through seven and satisfies

\[
\mathsf P_2q=w_3-\lambda\mathbf1,\qquad
w_3=L_{-2}^3\mathbf1/6\in A,
\]
\[
\lambda=-\frac{n(72n^2-90n+37)}{16}\in S^\times.
\tag{9}
\]

Set

\[
v_0=\mathsf Bq,\qquad
\mathsf B=L_{-5}+3L_{-4}+3L_{-3}+L_{-2}.
\tag{10}
\]

The previous calculation proved that \((v_0,0,w_3)\) satisfies the full three polynomial equations over \(F\), with \(\mathcal E(v_0)=\lambda\), but that \(v_0\notin\mathcal K\). It also excluded repair by an additional \(\mathsf A\)-column with an actual first compensator when no translation column is present.

The new exact trace is

\[
\boxed{
\tau_7(v_0)
=-\frac{
13205160n^3-12470850n^2+88561461n+2267212
}{240}.
}
\tag{11}
\]

The numerator is \(1\pmod3\), while \(240\) has exactly one factor of three. Therefore

\[
\boxed{v_3(\tau_7(v_0))=-1.}
\tag{12}
\]

The same conclusion holds after the standing coefficient extension: the valuation relative to its uniformizer is \(-v_\varpi(3)\).

The certificate computes ordinary zero modes directly in the finite vacuum PBW basis. Its recursive identity, for \(r\ge2\), is

\[
(L_{-r}a)_k
=\sum_{j\ge0}\binom{r+j-2}{j}
\left(L_{-r-j}a_{k+j}
+(-1)^r a_{k-r+1-j}L_{j-1}\right).
\tag{13}
\]

On each finite input only finitely many terms survive. Summing diagonal coefficients in the four-dimensional space \(\mathcal W_7\) gives (11), with no inverse Gram matrix or numerical specialization. The smaller physical traces pass integrality; for example

\[
\tau_3(v_0)=-\frac{9n(60n^2-75n+61)}5,
\]
\[
\tau_4(v_0)=-\frac{7272n^3-9090n^2+13097n+64}{8}.
\tag{14}
\]

Thus the physical degree-seven trace supplies a new obstruction that the earlier degree-two, three, and four compression tests did not detect.

## An actual class of exact order three

The finite PBW formula for \(q\) has the additional property

\[
3q\in A\cap\mathcal W.
\tag{15}
\]

Every coefficient of \(3q\) has denominator prime to three; the certificate checks this directly. Since \(\omega\in I\), every ordinary stress mode sends \(A\) into \(I\). Hence

\[
\boxed{
3v_0=\mathsf B(3q)\in I\cap\mathcal W,\qquad
v_0\in\tfrac13 I\cap\mathcal W\subseteq U\cap\mathcal W.
}
\tag{16}
\]

In particular \(v_0\) is an actual dual-lattice input, even though it is not in the relation lattice \(\mathcal K\). Also \(3v_0\in A\cap\mathcal W\subseteq\mathcal K\).

Let \(D(\mathcal U/\mathcal K)\) denote the projected carrier modulo all supplied divided translation relations. By (4), (7), and (8), the character

\[
\tau_7\pmod S:
D(\mathcal U/\mathcal K)\longrightarrow F/S
\tag{17}
\]

is well defined. Equation (12) gives a nonzero value of exact additive order three on \(v_0\). Together with (16), this proves

\[
\boxed{
[v_0]\text{ has exact order three in }
D(\mathcal U/\mathcal K).
}
\tag{18}
\]

The same character detects its class in the original actual carrier via the projection map. This is a nonzero translation-quotient class, not a nonzero-source element of the secondary relation kernel: the latter requires the first state itself to belong to \(\mathcal K\).

The detector can be calibrated to the prescribed value on this one input. Let \(N\) be the numerator polynomial in (11), and put \(M=72n^2-90n+37\). The scalar

\[
a=\frac{5n^2M}{4N}\in S^\times
\quad\text{satisfies}\quad
a\,\tau_7(v_0)=\nu\lambda=\nu\mathcal E(v_0).
\tag{18a}
\]

Thus \(a\tau_7\pmod S\) is an actual translation-invariant linking character with exactly this source value on \(v_0\). This one-input calibration is not a full stress Ward solution.

## No finite rational translation repair

For every finite rational state \(t\), equations (4), (7), and (12) imply

\[
\boxed{v_0+Ht\notin\mathcal K.}
\tag{19}
\]

Otherwise \(\tau_7(v_0+Ht)=\tau_7(v_0)\) would be both integral and nonintegral. The same proof excludes adding any finite rational linear combination of the divided relations (8). Therefore arbitrary translation columns in the first output cannot repair this fixed candidate, regardless of choices made for the other two outputs.

The result concerns \(v_0\) plus translation relations. It does not exclude simultaneous independent \(\mathsf A\)- and \(H\)-changes whose first compensator is also modified by further rational stress columns. The general mixed three-output source condition remains open.
