# Finite resonant mode returns in the ternary sector

The resonant shift \(3t\) has an exact finite expansion into three original seed return matrices. Its ordinary trace and its single-cyclic trace have different compressed diagonal terms, and both retain an explicit integral norm correction. The corrections use only source and intermediate grades through \(3n\), with the original witness fields and their modes.

This note records author derivations, without an independent-review claim. The [entry](../ENTRY.md) was read in full. The higher-circle congruence and the literal row \(\alpha^3\omega^{\otimes3}+N\Xi_\alpha\) from [ternary-regular-current-evaluation.md](ternary-regular-current-evaluation.md#complete-higher-circle-trace-congruence) are inputs. The clearing scalar, every norm primitive, and the collective cap terms remain retained.

## Resonant mode and finite grade

Fix homogeneous seed states \(a,b\), of weights \(h,\ell\). Write their degree-shifting modes as
\[
a_d=a_{h-1-d},\qquad b_d=b_{\ell-1-d}.
\tag{1}
\]
Thus \(a_d,b_d\) raise ordinary conformal degree by \(d\). For the cube states \(u=a^{\otimes3}\), \(v=b^{\otimes3}\), their actual modes are
\[
U_s=\sum_{d_1+d_2+d_3=s}a_{d_1}\otimes a_{d_2}\otimes a_{d_3},
\qquad
V_s=\sum_{e_1+e_2+e_3=s}b_{e_1}\otimes b_{e_2}\otimes b_{e_3}.
\tag{2}
\]
Every effective sum is finite on the retained grades.

For \(1\le t\le n\), put \(r=n-t\), and retain
\[
E_{n,t}=V_{-3t}U_{3t}-U_{-3t}V_{3t}
\quad\text{on }(S^{\otimes3})_{3r}.
\tag{3}
\]
The middle grade in either composition is \(3n\). All individual tensor grades before and after the first mode therefore lie between zero and \(3n\).

For \(m,k\ge0\), define the actual seed matrices
\[
M^+_{m,k}=b_{m-k}a_{k-m}:S_m\longrightarrow S_m,
\qquad
M^-_{m,k}=a_{m-k}b_{k-m}:S_m\longrightarrow S_m,
\tag{4}
\]
and their traces \(f^\pm_{m,k}=\operatorname{Tr}_{S_m}M^\pm_{m,k}\).
No duality inverse is used: these are compositions of the original integral seed modes.

## Ordinary trace and its complete orbit correction

Expanding (2), then taking the ordinary tensor trace, forces the lowering mode in each slot to return that same slot to its starting grade. Hence
\[
\boxed{
\operatorname{Tr}_{(S^{\otimes3})_{3r}}E_{n,t}
=
\sum_{\substack{m_1+m_2+m_3=3r\\k_1+k_2+k_3=3n}}
\left(
\prod_{i=1}^3 f^+_{m_i,k_i}
-\prod_{i=1}^3 f^-_{m_i,k_i}
\right).
}
\tag{5}
\]
Every index is nonnegative. In particular this formula includes mixed positive and negative slotwise shifts \(k_i-m_i\); they are not restricted individually to \(t\).

Cyclically rotate the three pairs \((m_i,k_i)\). The unique fixed tuple has \(m_i=r,k_i=n\) for all \(i\). Every other orbit has length three, and its summands in (5) are equal. Define \(\mathcal O_{n,t}(a,b)\) to be the sum of one representative from each nonconstant orbit, using the parenthesized full return in (5). Then
\[
\boxed{
\operatorname{Tr}_{(S^{\otimes3})_{3r}}E_{n,t}
=(f^+_{r,n})^3-(f^-_{r,n})^3+3\mathcal O_{n,t}(a,b).
}
\tag{6}
\]
This is an exact integral formula, before reduction modulo nine. The orbit correction is retained; division by three would expose its full value.

## Cyclic trace and rectangular return

Let \(\sigma\) be the right cyclic permutation. A cyclic return does not require each two-mode slot to preserve its own grade. For the same nonnegative index tuples, set \(m_4=m_1\) and define
\[
C_i^+=b_{m_{i+1}-k_i}a_{k_i-m_i}:S_{m_i}\longrightarrow S_{m_{i+1}},
\]
\[
C_i^-=a_{m_{i+1}-k_i}b_{k_i-m_i}:S_{m_i}\longrightarrow S_{m_{i+1}}.
\tag{7}
\]
Literal contraction with the three functional duals gives
\[
\boxed{
\operatorname{Tr}_{(S^{\otimes3})_{3r}}(\sigma E_{n,t})
=
\sum_{\substack{\sum m_i=3r\\\sum k_i=3n}}
\operatorname{Tr}_{S_{m_1}}
\left(C_3^+C_2^+C_1^+-C_3^-C_2^-C_1^-\right).
}
\tag{8}
\]
The middle grade within \(C_i^\pm\) is the retained \(k_i\). Each summand is an actual six-mode loop; it cannot be replaced by a product of its three scalar two-point traces.

Rectangular trace cyclicity makes the summand in (8) invariant under cyclic rotation of the pairs. Define \(\mathcal C_{n,t}(a,b)\) as its sum over the nonconstant orbits. Then
\[
\boxed{
\operatorname{Tr}_{(S^{\otimes3})_{3r}}(\sigma E_{n,t})
=\operatorname{Tr}_{S_r}
\left((M^+_{r,n})^3-(M^-_{r,n})^3\right)
+3\mathcal C_{n,t}(a,b).
}
\tag{9}
\]
The cyclic compression is therefore explicit, with all nonconstant mode and grade orbits still present. All sums in (5)–(9) are finite and use only grades at most \(3n\).

## Arbitrary signed resonant shift

The same calculation has a reusable form. For integers \(r,t\) with \(r\ge0\) and \(r+t\ge0\), define
\[
\mathcal B_\epsilon(r,t;a,b)
=\operatorname{Tr}_{(S^{\otimes3})_{3r}}
\bigl(\epsilon V_{-3t}U_{3t}\bigr),
\qquad \epsilon=1,\sigma.
\tag{10}
\]
Set it to zero if either required grade is negative. The positive halves of (5) and (8) give
\[
\boxed{
\mathcal B_1(r,t;a,b)
=\sum_{\substack{\sum m_i=3r\\\sum k_i=3(r+t)}}
\prod_i f^+_{m_i,k_i},
}
\tag{11}
\]
\[
\boxed{
\mathcal B_\sigma(r,t;a,b)
=\sum_{\substack{\sum m_i=3r\\\sum k_i=3(r+t)}}
\operatorname{Tr}_{S_{m_1}}(C_3^+C_2^+C_1^+).
}
\tag{12}
\]
The definitions of the matrices in (4) and (7) are unchanged. This includes negative slot shifts and negative total \(t\), without discarding an intermediate grade. All seed grades are at most \(3\max(r,r+t)\).

Rectangular trace cyclicity gives the exact change of cut
\[
\boxed{
\mathcal B_\epsilon(r,t;a,b)
=\mathcal B_\epsilon(r+t,-t;b,a).
}
\tag{13}
\]
For the cyclic trace, the sheet permutation commutes with the original cube modes on both grades, so the same identity holds. It is not an identification of a cyclic seam with the original unpermuted endpoint complex.

Consequently the actual resonant commutator in the elliptic tail has the finite-difference formula
\[
\boxed{
\operatorname{Tr}_{(S^{\otimes3})_{3r}}
\bigl(\epsilon[U_{-3s},V_{3s}]\bigr)
=
\mathcal B_\epsilon(r,s;b,a)
-\mathcal B_\epsilon(r-s,s;b,a).
}
\tag{14}
\]
The negative-grade convention includes the endpoint cases. Formula (14) is valid for either sign of \(s\). The original balanced return is instead
\[
\operatorname{Tr}_{(S^{\otimes3})_{3r}}
\bigl(\epsilon(V_{-3t}U_{3t}-U_{-3t}V_{3t})\bigr)
=
\mathcal B_\epsilon(r,t;a,b)-\mathcal B_\epsilon(r,t;b,a).
\tag{15}
\]
It changes sign under \((r,t)\mapsto(r+t,-t)\). Its \(t=0\) value is zero in both trace sectors, by the full commutator identity and equivariance.

In the parent's elliptic row, \(r=n-\ell\) and \(|s|\le\ell\). Thus every grade used in both terms of (14) is at most \(3n\). The external coefficient is the retained \(q^{3\ell}\); the internal shift \(3s\) does not replace that coefficient.

## Actual two-point OPE data

For fixed shift \(d\), define the actual two-point return series
\[
F_d^+(q)=\sum_{m\ge0}q^m
\operatorname{Tr}_{S_m}(b_{-d}a_d),
\qquad
Z_j(q)=\sum_{m\ge0}q^m
\operatorname{Tr}_{S_m}o(a_jb).
\tag{16}
\]
A term with an impossible intermediate grade is zero. The full mode commutator and rectangular cyclicity give
\[
[a_d,b_{-d}]
=\sum_{j\ge0}\binom{h-1-d}{j}o(a_jb),
\]
\[
\boxed{
(q^d-1)F_d^+(q)
=\sum_{j\ge0}\binom{h-1-d}{j}Z_j(q).
}
\tag{17}
\]
Every singular OPE state, including a possible vacuum output, remains in the sum. Only finitely many \(j\) occur for the fixed inputs.

For \(d>0\), the coefficient formula is
\[
\boxed{
f^+_{m,m+d}
=
-\sum_{j\ge0}\binom{h-1-d}{j}
\sum_{\ell=0}^{\lfloor m/d\rfloor}
\operatorname{Tr}_{S_{m-\ell d}}o(a_jb).
}
\tag{18}
\]
For \(d=-s<0\), it is
\[
\boxed{
f^+_{m,m-s}
=
\sum_{j\ge0}\binom{h-1+s}{j}
\sum_{\ell=1}^{\lfloor m/s\rfloor}
\operatorname{Tr}_{S_{m-\ell s}}o(a_jb).
}
\tag{19}
\]
The opposite orientation uses \(a,b\) exchanged. The zero-shift value remains the actual mixed zero-mode moment
\[
f^+_{m,m}=\operatorname{Tr}_{S_m}(o(b)o(a)).
\tag{20}
\]
The zero-mode commutator relation does not determine (20).

Equations (18)–(20) reduce every scalar factor in the ordinary orbit sum to finite original OPE traces and retained zero-mode pair moments. The only formal denominators used to obtain them are \(1-q^d\), which are units. No inverse to three or to the invariant Gram matrix occurs.

For a compact generating expression, retain two separate nonnegative grade variables:
\[
\mathscr F^\pm(x,y)=\sum_{m,k\ge0}f^\pm_{m,k}x^my^k.
\tag{21}
\]
Then (5) is
\[
[x^{3r}y^{3n}]
\bigl((\mathscr F^+)^3-(\mathscr F^-)^3\bigr).
\tag{22}
\]
The actual annular two-point series is \(\mathscr F^+(q/z,z)\). The two-grade form (21) makes the finiteness of the selected coefficient explicit. It is a mode-return series, not a character operation.

## Ordinary and cyclic correction remain different

Let \(M^\pm=M^\pm_{r,n}\). Subtracting (9) from (6) gives the exact discrepancy
\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_{(S^{\otimes3})_{3r}}E_{n,t}
-\operatorname{Tr}_{(S^{\otimes3})_{3r}}(\sigma E_{n,t})\\
&\quad=
(\operatorname{Tr}M^+)^3-(\operatorname{Tr}M^-)^3
-\operatorname{Tr}\bigl((M^+)^3-(M^-)^3\bigr)
+3(\mathcal O_{n,t}-\mathcal C_{n,t}).
\end{aligned}}
\tag{23}
\]
The first line of the right side is the already known finite matrix cyclic discrepancy from [the node comparison](ternary-node-frobenius.md#integral-witt-correction-with-all-modes). Its division by three is integral, but its value is not set to zero here. The second line is a separate sum of actual nonconstant mode and grade returns.

At the lower vacuum grade \(r=0\), every \(S_{m_i}\) is \(S_0=R\). All rectangular factors in (7) are then scalar maps on that same line, so the ordinary and cyclic formulas agree term by term, including their orbit corrections. This observation concerns the lower vacuum return in (3). It does not change the original creator-cube coefficient \(D^3q^{3n}c_0^{\otimes3}\), whose ordinary and cyclic comparison still retains the \(D^3-D\) contact.

## Literal holomorphic matrix relation

Now use the original witness pairs \(a=u_i,b=v_i\), with the same \(\alpha\) as in the parent row. For \(1\le t\le n\), transport the compressed diagonal return to the common upper grade:
\[
P_{i,t}=a_t b_{-t}\big|_{S_n},
\qquad
Q_{i,t}=b_t a_{-t}\big|_{S_n}.
\tag{24}
\]
Rectangular cyclicity, with every intermediate \(S_{n-t}\) retained, gives
\[
f^+_{n-t,n}=\operatorname{Tr}_{S_n}P_{i,t},
\qquad
f^-_{n-t,n}=\operatorname{Tr}_{S_n}Q_{i,t},
\]
\[
\boxed{
\operatorname{Tr}_{S_{n-t}}
\bigl((M^+_{n-t,n})^3-(M^-_{n-t,n})^3\bigr)
=
\operatorname{Tr}_{S_n}(P_{i,t}^3-Q_{i,t}^3).
}
\tag{25}
\]
The accepted complete circle identity is the actual matrix equality
\[
\boxed{
\sum_{i,t}t(P_{i,t}-Q_{i,t})=\alpha n I_{S_n}.
}
\tag{26}
\]
Thus all compressed cyclic terms can be compared at the original critical grade, without a new pairing or a change in the clearing scalar.

For completeness, the mixed witness terms in cubing (26) have a finite labelled expression. Let the index set consist of \(\lambda=(i,t,+)\) and \((i,t,-)\), and put
\[
C_{i,t,+}=tP_{i,t},\qquad C_{i,t,-}=-tQ_{i,t}.
\]
Let
\[
\mathcal M_n
=\sum_{\substack{[(\lambda_1,\lambda_2,\lambda_3)]_{C_3}\\
\text{not all equal}}}
\operatorname{Tr}_{S_n}(C_{\lambda_3}C_{\lambda_2}C_{\lambda_1}).
\tag{27}
\]
This is the literal mixed-witness trace sum; each factor is an actual two-mode return through its labelled lower grade. Expanding (26) and grouping only cyclically identical traces gives
\[
\sum_{i,t}t^3\operatorname{Tr}_{S_n}(P_{i,t}^3-Q_{i,t}^3)
=\alpha^3n^3D-3\mathcal M_n.
\tag{28}
\]
Writing \(\delta_3(t)=(t-t^3)/3\in\mathbb Z\), equations (9), (25), and (28) yield
\[
\boxed{
\begin{aligned}
\sum_{i,t}t\,
\operatorname{Tr}_{(S^{\otimes3})_{3(n-t)}}
(\sigma E_{n,t}^{(i)})
={}&\alpha^3n^3D\\
&+3\left[
\sum_{i,t}t\,\mathcal C_{n,t}(u_i,v_i)
+\sum_{i,t}\delta_3(t)
 \operatorname{Tr}_{S_n}(P_{i,t}^3-Q_{i,t}^3)
-\mathcal M_n
\right].
\end{aligned}}
\tag{29}
\]
This is an exact finite mixed resonant identity for the cyclic sector. The energy-weight coefficient \(\delta_3(t)\) is recorded only as part of expanding the fixed operator identity. It is not applied to \(\alpha\), and no denominator saturation is inferred.

The ordinary sector remains the product-of-traces formula (6); it is not replaced by (29). Its comparison with (29) is precisely (23), with all its divided corrections retained.

## Physical normalization and remaining source

Moving the original higher-circle return from upper grade \(3n\) to lower grade \(3(n-t)\) changes its propagator cut. The weighted lower return carries the compensating factor \(q^{3t}\), so
\[
q^{3t}\,q^{3(n-t)}\,q^{-3n}=1.
\tag{30}
\]
For the parent's elliptic tail at grade \(3(n-\ell)\), the corresponding external factor is \(q^{3\ell}\). Neither is silently replaced by the internal slot shifts in (7).

The actual two-point and rectangular six-mode formulas now evaluate every resonant return in the parent congruence, for arbitrary witness states and either signed shift. The finite data are the original seed modes through grade \(3n\), the complete singular OPE states in (17), and the fixed holomorphic witness in (26). The state norm \(\Xi_\alpha\), the ordinary/cyclic discrepancy (23), every elliptic-tail coefficient, the collective \(\mu_3\) cap, and the original vacuum contact remain separate retained source terms.

No vanishing of these corrections is proved here. The result supplies the finite mixed-return formula needed to compare them without replacing a cyclic six-mode loop by an ordinary product trace or cancelling \(\alpha^3\).
